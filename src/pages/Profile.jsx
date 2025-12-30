import { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { categoriesAPI } from '../api/categories';
import { transactionsAPI } from '../api/transactions';
import Layout from '../components/Layout';
import jsPDF from 'jspdf';
import * as XLSX from 'xlsx';

const Profile = () => {
  const { user } = useAuth();
  const [categories, setCategories] = useState([]);
  const [newCategory, setNewCategory] = useState('');
  const [loading, setLoading] = useState(false);
  const [darkMode, setDarkMode] = useState(
    localStorage.getItem('darkMode') === 'true' || 
    (!localStorage.getItem('darkMode') && window.matchMedia('(prefers-color-scheme: dark)').matches)
  );

  useEffect(() => {
    loadCategories();
    applyDarkMode();
  }, []);

  useEffect(() => {
    applyDarkMode();
  }, [darkMode]);

  const applyDarkMode = () => {
    if (darkMode) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
    localStorage.setItem('darkMode', darkMode.toString());
  };

  const loadCategories = async () => {
    try {
      const data = await categoriesAPI.getAll();
      setCategories(data);
    } catch (error) {
      console.error('Error loading categories:', error);
    }
  };

  const handleAddCategory = async (e) => {
    e.preventDefault();
    if (!newCategory.trim()) return;

    try {
      setLoading(true);
      await categoriesAPI.create({ name: newCategory.trim() });
      setNewCategory('');
      loadCategories();
    } catch (error) {
      console.error('Error adding category:', error);
      alert('Erreur lors de l\'ajout de la catégorie');
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteCategory = async (id) => {
    if (window.confirm('Êtes-vous sûr de vouloir supprimer cette catégorie ?')) {
      try {
        await categoriesAPI.delete(id);
        loadCategories();
      } catch (error) {
        console.error('Error deleting category:', error);
        alert('Erreur lors de la suppression');
      }
    }
  };

  const exportToPDF = async () => {
    try {
      const data = await transactionsAPI.getAll(1, 1000);
      const transactions = data.transactions || [];

      const doc = new jsPDF();
      doc.setFontSize(18);
      doc.text('Mes Transactions', 14, 22);

      let y = 30;
      doc.setFontSize(12);
      transactions.forEach((transaction, index) => {
        if (y > 280) {
          doc.addPage();
          y = 20;
        }
        doc.text(
          `${index + 1}. ${transaction.type === 'income' ? 'Revenu' : 'Dépense'} - ${transaction.amount} CFA - ${transaction.category} - ${new Date(transaction.date).toLocaleDateString('fr-FR')}`,
          14,
          y
        );
        y += 10;
      });

      doc.save('transactions.pdf');
    } catch (error) {
      console.error('Error exporting PDF:', error);
      alert('Erreur lors de l\'export PDF');
    }
  };

  const exportToExcel = async () => {
    try {
      const data = await transactionsAPI.getAll(1, 1000);
      const transactions = data.transactions || [];

      const worksheet = XLSX.utils.json_to_sheet(
        transactions.map((t) => ({
          Type: t.type === 'income' ? 'Revenu' : 'Dépense',
          Montant: t.amount,
          Catégorie: t.category,
          Description: t.description || '',
          Date: new Date(t.date).toLocaleDateString('fr-FR'),
        }))
      );
      const workbook = XLSX.utils.book_new();
      XLSX.utils.book_append_sheet(workbook, worksheet, 'Transactions');
      XLSX.writeFile(workbook, 'transactions.xlsx');
    } catch (error) {
      console.error('Error exporting Excel:', error);
      alert('Erreur lors de l\'export Excel');
    }
  };

  return (
    <Layout>
      <div className="max-w-4xl mx-auto space-y-6">
        <h1 className="text-3xl font-bold text-gray-900 dark:text-gray-100">Profil</h1>

        {/* Informations utilisateur */}
        <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
          <h2 className="text-xl font-semibold text-gray-900 dark:text-gray-100 mb-4">
            Informations personnelles
          </h2>
          <div className="space-y-2">
            <p className="text-gray-700 dark:text-gray-300">
              <span className="font-medium">Nom:</span> {user?.name || 'N/A'}
            </p>
            <p className="text-gray-700 dark:text-gray-300">
              <span className="font-medium">Email:</span> {user?.email || 'N/A'}
            </p>
          </div>
        </div>

        {/* Thème */}
        <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
          <h2 className="text-xl font-semibold text-gray-900 dark:text-gray-100 mb-4">
            Préférences
          </h2>
          <div className="flex items-center justify-between">
            <div>
              <p className="text-gray-700 dark:text-gray-300 font-medium">Thème</p>
              <p className="text-sm text-gray-500 dark:text-gray-400">Choisir entre le thème clair et sombre</p>
            </div>
            <button
              onClick={() => setDarkMode(!darkMode)}
              className="px-4 py-2 bg-primary-600 hover:bg-primary-700 text-white rounded-lg transition-colors"
            >
              {darkMode ? 'Thème clair' : 'Thème sombre'}
            </button>
          </div>
        </div>

        {/* Export */}
        <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
          <h2 className="text-xl font-semibold text-gray-900 dark:text-gray-100 mb-4">
            Export des données
          </h2>
          <div className="flex gap-4">
            <button
              onClick={exportToPDF}
              className="px-6 py-3 bg-red-600 hover:bg-red-700 text-white rounded-lg transition-colors"
            >
              Exporter en PDF
            </button>
            <button
              onClick={exportToExcel}
              className="px-6 py-3 bg-green-600 hover:bg-green-700 text-white rounded-lg transition-colors"
            >
              Exporter en Excel
            </button>
          </div>
        </div>

        {/* Catégories */}
        <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm p-6 border border-gray-200 dark:border-gray-700">
          <h2 className="text-xl font-semibold text-gray-900 dark:text-gray-100 mb-4">
            Mes catégories
          </h2>

          <form onSubmit={handleAddCategory} className="mb-6">
            <div className="flex gap-4">
              <input
                type="text"
                value={newCategory}
                onChange={(e) => setNewCategory(e.target.value)}
                placeholder="Nouvelle catégorie"
                className="flex-1 px-4 py-3 border border-gray-300 dark:border-gray-600 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent bg-white dark:bg-gray-700 text-gray-900 dark:text-gray-100"
              />
              <button
                type="submit"
                disabled={loading || !newCategory.trim()}
                className="px-6 py-3 bg-primary-600 hover:bg-primary-700 text-white rounded-lg transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {loading ? 'Ajout...' : 'Ajouter'}
              </button>
            </div>
          </form>

          <div className="space-y-2">
            {((Array.isArray(categories) ? categories : (categories?.results || []))).length === 0 ? (
              <p className="text-gray-500 dark:text-gray-400">Aucune catégorie personnalisée</p>
            ) : (
              (Array.isArray(categories) ? categories : (categories?.results || [])).map((category) => (
                <div
                  key={category.id}
                  className="flex items-center justify-between p-3 bg-gray-50 dark:bg-gray-700 rounded-lg"
                >
                  <span className="text-gray-900 dark:text-gray-100">{category.name}</span>
                  <button
                    onClick={() => handleDeleteCategory(category.id)}
                    className="text-red-600 hover:text-red-700 dark:text-red-400 dark:hover:text-red-300 text-sm"
                  >
                    Supprimer
                  </button>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </Layout>
  );
};

export default Profile;

