// Foundify common UI helpers shared across pages
(function () {
  function bySel(sel, root = document) { return root.querySelector(sel); }

  function initHeaderAuthState() {
    const user = (window.Api && window.Api.currentUser && window.Api.currentUser()) || null;
    // Simple UX: adjust Login/Profile link visibility; keep markup intact
    const profileLink = document.querySelector('a[href="profile.html"]');
    const loginLink = document.querySelector('a[href="login.html"]');
    if (!profileLink || !loginLink) return;
    if (user && user.isLoggedIn) {
      // emphasize profile when logged in
      loginLink.textContent = 'Logout';
      loginLink.addEventListener('click', function (e) {
        e.preventDefault();
        try { window.Api.logout(); } catch {}
        window.location.href = 'index.html';
      });
    } else {
      // default login link
      loginLink.textContent = 'Login';
    }
  }

  function initIndexReportLock() {
    const reportButton = bySel('#reportButton');
    const lockIcon = bySel('#lockIcon');
    const reportMessage = bySel('#reportMessage');
    if (!reportButton || !lockIcon || !reportMessage) return; // not on index
    const user = (window.Api && window.Api.currentUser && window.Api.currentUser()) || null;
    if (user && user.isLoggedIn) {
      reportButton.classList.remove('locked');
      reportButton.href = 'report.html';
      lockIcon.className = 'fas fa-check-circle';
      reportMessage.textContent = 'You can now report lost or found items to help our community.';
      const tooltip = reportButton.querySelector('.locked-tooltip');
      if (tooltip) tooltip.textContent = 'Click to report an item';
    } else {
      reportButton.classList.add('locked');
      reportButton.href = 'login.html';
      reportButton.addEventListener('click', function (e) {
        if (this.classList.contains('locked')) {
          e.preventDefault();
          window.location.href = 'login.html';
        }
      });
    }
  }

  // Public entry called by pages
  window.initializePage = function initializePage() {
    initHeaderAuthState();
    initIndexReportLock();
  };
})();

