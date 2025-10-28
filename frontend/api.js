// Foundify Frontend API helper
// Base URL: change via localStorage key `FOUNDIFY_API_BASE` if needed
(function () {
  const DEFAULT_BASE = 'http://localhost:5000';
  const BASE = (typeof localStorage !== 'undefined' && localStorage.getItem('FOUNDIFY_API_BASE')) || DEFAULT_BASE;

  async function request(path, { method = 'GET', body, headers = {} } = {}) {
    const opts = { method, headers: { 'Content-Type': 'application/json', ...headers } };
    if (body !== undefined) opts.body = JSON.stringify(body);
    const res = await fetch(`${BASE}${path}`, opts);
    let data;
    try { data = await res.json(); } catch (e) { data = null; }
    if (!res.ok) {
      const message = (data && (data.error || data.message)) || `HTTP ${res.status}`;
      const err = new Error(message);
      err.status = res.status;
      err.data = data;
      throw err;
    }
    return data;
  }

  function setAuthUser(user) {
    if (typeof localStorage === 'undefined') return;
    localStorage.setItem('foundifyCurrentUser', JSON.stringify({
      id: user.id,
      name: user.name || '',
      email: user.email,
      isLoggedIn: true
    }));
  }

  function getAuthUser() {
    if (typeof localStorage === 'undefined') return null;
    try { return JSON.parse(localStorage.getItem('foundifyCurrentUser')); } catch { return null; }
  }

  function clearAuthUser() {
    if (typeof localStorage === 'undefined') return;
    localStorage.removeItem('foundifyCurrentUser');
  }

  // Public API
  const Api = {
    baseUrl: BASE,
    resolveImageUrl: (path) => {
      if (!path) return '';
      if (path.startsWith('http://') || path.startsWith('https://') || path.startsWith('data:')) return path;
      if (path.startsWith('/static/uploads/')) {
        const filename = path.replace(/^\/static\/uploads\//, '');
        return `${BASE}/api/uploads/${filename}`;
      }
      if (path.startsWith('/')) return `${BASE}${path}`;
      return path;
    },
    isRenderableImage: (path) => {
      if (!path) return false;
      if (path.startsWith('data:')) {
        // Heuristic: truncated data URLs are short; real ones are long
        return path.length > 200 && path.includes(';base64,');
      }
      return true;
    },
    // health/test
    test: () => request('/api/test'),

    // auth
    signup: async ({ name, email, password, confirm_password, phone }) => {
      const data = await request('/api/auth/signup', { method: 'POST', body: { name, email, password, confirm_password, phone } });
      // server returns { message, user: { id, name, email } }
      if (data && data.user) setAuthUser(data.user);
      return data;
    },
    login: async ({ email, password }) => {
      const data = await request('/api/auth/login', { method: 'POST', body: { email, password } });
      if (data && data.user) setAuthUser(data.user);
      return data;
    },
    logout: () => { clearAuthUser(); },
    currentUser: () => getAuthUser(),

    // items (lost)
    createLostItem: async (payload) => {
      return request('/api/lost-items', { method: 'POST', body: payload });
    },
    getLostItems: async () => {
      return request('/api/lost-items');
    },

    // items (found)
    createFoundItem: async (payload) => {
      return request('/api/found-items', { method: 'POST', body: payload });
    },
    getFoundItems: async () => {
      return request('/api/found-items');
    },

    // photo match (optional usage)
    startPhotoMatch: async ({ lost_photo_url, found_photo_url }) => {
      return request('/api/photo-match/upload', { method: 'POST', body: { lost_photo_url, found_photo_url } });
    },
    getPhotoMatchProgress: async (sessionId) => {
      return request(`/api/photo-match/progress/${encodeURIComponent(sessionId)}`);
    },
    getPhotoMatchResults: async (sessionId) => {
      return request(`/api/photo-match/results/${encodeURIComponent(sessionId)}`);
    },
  };

  window.Api = Api;
})();
