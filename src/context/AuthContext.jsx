import { createContext, useContext, useState, useEffect } from 'react';
import { authAPI } from '../api/auth';

const AuthContext = createContext(null);

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  useEffect(() => {
    const token = localStorage.getItem('token');
    const storedUser = localStorage.getItem('user');
    const refresh = localStorage.getItem('refresh');

    console.log('Auth init:', { tokenPresent: !!token, refreshPresent: !!refresh, userPresent: !!storedUser });

    if (token && storedUser) {
      try {
        setUser(JSON.parse(storedUser));
        setIsAuthenticated(true);
      } catch (error) {
        console.error('Error parsing user data:', error);
        localStorage.removeItem('token');
        localStorage.removeItem('user');
      }
      console.log('Auth state after init (token present):', { isAuthenticated: true });
      setLoading(false);
      return;
    }

    if (refresh && !token) {
      (async () => {
        try {
          const data = await authAPI.refresh(refresh);
          const newAccess = data.access || data.token;
          if (newAccess) {
            localStorage.setItem('token', newAccess);
            const storedUser2 = localStorage.getItem('user');
            if (storedUser2) setUser(JSON.parse(storedUser2));
            setIsAuthenticated(true);
            console.log('Refresh success: new access token stored');
          }
        } catch (err) {
          localStorage.removeItem('token');
          localStorage.removeItem('user');
          localStorage.removeItem('refresh');
          setUser(null);
          setIsAuthenticated(false);
          console.log('Refresh failed: cleared storage');
        } finally {
          setLoading(false);
        }
      })();
      return;
    }

    console.log('Auth state after init (no token/refresh):', { isAuthenticated: false });
    setLoading(false);
  }, []);

  const login = async (email, password) => {
    try {
      const response = await authAPI.login(email, password);
      const { token, refresh, user: userData } = response;

      if (token) localStorage.setItem('token', token);
      if (refresh) localStorage.setItem('refresh', refresh);
      if (userData) localStorage.setItem('user', JSON.stringify(userData));

      setUser(userData);
      setIsAuthenticated(true);
      console.log('Login success:', { user: userData?.email, hasToken: !!token, hasRefresh: !!refresh });
      return { success: true };
    } catch (error) {
      return {
        success: false,
        error: error.response?.data?.message || 'Erreur de connexion',
      };
    }
  };

  const register = async (userData) => {
    try {
      const response = await authAPI.register(userData);
      const { token, refresh, user: newUser } = response;

      if (token) localStorage.setItem('token', token);
      if (refresh) localStorage.setItem('refresh', refresh);
      if (newUser) localStorage.setItem('user', JSON.stringify(newUser));

      setUser(newUser);
      setIsAuthenticated(true);
      console.log('Register success:', { user: newUser?.email, hasToken: !!token, hasRefresh: !!refresh });
      return { success: true };
    } catch (error) {
      let errorMessage = 'Erreur lors de l\'inscription';
      if (error.response?.data) {
        const data = error.response.data;
        if (typeof data === 'string') {
          errorMessage = data;
        } else if (data.message) {
          errorMessage = data.message;
        } else {
          const firstKey = Object.keys(data)[0];
          if (firstKey && data[firstKey]) {
            errorMessage = Array.isArray(data[firstKey]) ? data[firstKey][0] : data[firstKey];
          }
        }
      }
      return {
        success: false,
        error: errorMessage,
      };
    }
  };

  const logout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('user');
    localStorage.removeItem('refresh');
    setUser(null);
    setIsAuthenticated(false);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        isAuthenticated,
        loading,
        login,
        register,
        logout,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

export default AuthContext;


