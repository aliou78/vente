// MonBudget - JavaScript principal

document.addEventListener('DOMContentLoaded', function() {
    // Initialisation des composants
    initializeDarkMode();
    initializeTooltips();
    initializeFormValidation();
    initializeAutoSave();
    initializeCharts();
});

// Dark mode functionality
function initializeDarkMode() {
    const darkModeToggle = document.getElementById('darkModeToggle');
    const body = document.body;

    // Vérifier la préférence stockée
    const isDarkMode = localStorage.getItem('darkMode') === 'true';
    if (isDarkMode) {
        body.setAttribute('data-bs-theme', 'dark');
    }

    // Créer le bouton de basculement si nécessaire
    if (!darkModeToggle) {
        createDarkModeToggle();
    }

    // Gérer le clic sur le bouton
    document.addEventListener('click', function(e) {
        if (e.target.closest('#darkModeToggle')) {
            toggleDarkMode();
        }
    });
}

function createDarkModeToggle() {
    const toggle = document.createElement('button');
    toggle.id = 'darkModeToggle';
    toggle.className = 'btn btn-outline-secondary dark-mode-toggle';
    toggle.innerHTML = '<i class="bi bi-moon"></i>';
    toggle.title = 'Basculer le mode sombre';
    document.body.appendChild(toggle);
}

function toggleDarkMode() {
    const body = document.body;
    const isDark = body.getAttribute('data-bs-theme') === 'dark';

    if (isDark) {
        body.removeAttribute('data-bs-theme');
        localStorage.setItem('darkMode', 'false');
        document.getElementById('darkModeToggle').innerHTML = '<i class="bi bi-moon"></i>';
    } else {
        body.setAttribute('data-bs-theme', 'dark');
        localStorage.setItem('darkMode', 'true');
        document.getElementById('darkModeToggle').innerHTML = '<i class="bi bi-sun"></i>';
    }
}

// Initialiser les tooltips Bootstrap
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Validation des formulaires
function initializeFormValidation() {
    const forms = document.querySelectorAll('.needs-validation');

    Array.from(forms).forEach(form => {
        form.addEventListener('submit', event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });
}

// Auto-save pour les formulaires
function initializeAutoSave() {
    const forms = document.querySelectorAll('form[data-autosave]');

    forms.forEach(form => {
        const inputs = form.querySelectorAll('input, select, textarea');

        inputs.forEach(input => {
            input.addEventListener('input', debounce(() => {
                saveFormData(form);
            }, 1000));
        });

        // Restaurer les données sauvegardées
        loadFormData(form);
    });
}

function saveFormData(form) {
    const formData = new FormData(form);
    const data = {};

    for (let [key, value] of formData.entries()) {
        data[key] = value;
    }

    localStorage.setItem(`form_${form.id || 'default'}`, JSON.stringify(data));
}

function loadFormData(form) {
    const savedData = localStorage.getItem(`form_${form.id || 'default'}`);

    if (savedData) {
        try {
            const data = JSON.parse(savedData);

            Object.keys(data).forEach(key => {
                const input = form.querySelector(`[name="${key}"]`);
                if (input && input.type !== 'password') {
                    input.value = data[key];
                }
            });
        } catch (e) {
            console.warn('Erreur lors du chargement des données sauvegardées:', e);
        }
    }
}

// Fonction debounce
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Initialiser les graphiques
function initializeCharts() {
    // Cette fonction sera appelée par les templates qui ont des graphiques
    console.log('Charts initialized');
}

// Utilitaires pour les montants
function formatCurrency(amount) {
    return new Intl.NumberFormat('fr-FR', {
        style: 'decimal',
        minimumFractionDigits: 0,
        maximumFractionDigits: 0
    }).format(amount) + ' FCFA';
}

// Confirmation de suppression
function confirmDelete(message = 'Êtes-vous sûr de vouloir supprimer cet élément ?') {
    return confirm(message);
}

// Afficher un message de chargement
function showLoading(element) {
    element.classList.add('loading');
    element.disabled = true;
}

function hideLoading(element) {
    element.classList.remove('loading');
    element.disabled = false;
}

// Gestion des erreurs AJAX
function handleAjaxError(xhr, status, error) {
    console.error('Erreur AJAX:', error);

    let message = 'Une erreur est survenue.';

    if (xhr.status === 403) {
        message = 'Vous n\'avez pas les permissions nécessaires.';
    } else if (xhr.status === 404) {
        message = 'Ressource non trouvée.';
    } else if (xhr.status === 500) {
        message = 'Erreur serveur. Veuillez réessayer plus tard.';
    }

    showAlert(message, 'danger');
}

// Afficher une alerte
function showAlert(message, type = 'info') {
    const alertContainer = document.getElementById('alert-container') || createAlertContainer();

    const alertId = 'alert-' + Date.now();
    const alertHtml = `
        <div id="${alertId}" class="alert alert-${type} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        </div>
    `;

    alertContainer.insertAdjacentHTML('beforeend', alertHtml);

    // Auto-dismiss après 5 secondes
    setTimeout(() => {
        const alert = document.getElementById(alertId);
        if (alert) {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }
    }, 5000);
}

function createAlertContainer() {
    const container = document.createElement('div');
    container.id = 'alert-container';
    container.className = 'position-fixed top-0 end-0 p-3';
    container.style.zIndex = '1050';
    document.body.appendChild(container);
    return container;
}

// Animation des cartes
function animateCards() {
    const cards = document.querySelectorAll('.card');

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
            }
        });
    }, {
        threshold: 0.1
    });

    cards.forEach(card => {
        observer.observe(card);
    });
}

// Initialiser les animations
document.addEventListener('DOMContentLoaded', animateCards);

// Gestion des filtres en temps réel
function initializeRealTimeFilters() {
    const filterInputs = document.querySelectorAll('[data-realtime-filter]');

    filterInputs.forEach(input => {
        input.addEventListener('input', debounce(() => {
            applyFilters();
        }, 300));
    });
}

function applyFilters() {
    const form = document.querySelector('form[data-realtime-filter]');
    if (!form) return;

    const formData = new FormData(form);
    const params = new URLSearchParams();

    for (let [key, value] of formData.entries()) {
        if (value) {
            params.append(key, value);
        }
    }

    // Mettre à jour l'URL sans recharger la page
    const newUrl = window.location.pathname + '?' + params.toString();
    window.history.pushState({}, '', newUrl);

    // Recharger le contenu via AJAX
    loadFilteredContent(params);
}

function loadFilteredContent(params) {
    const container = document.querySelector('[data-filtered-content]');
    if (!container) return;

    showLoading(container);

    fetch(window.location.pathname + '?' + params.toString(), {
            headers: {
                'X-Requested-With': 'XMLHttpRequest'
            }
        })
        .then(response => response.text())
        .then(html => {
            container.innerHTML = html;
            hideLoading(container);
        })
        .catch(error => {
            console.error('Erreur lors du filtrage:', error);
            hideLoading(container);
        });
}

// Export des données
function exportToCSV() {
    const table = document.querySelector('table');
    if (!table) return;

    const rows = Array.from(table.querySelectorAll('tr'));
    const csvContent = rows.map(row => {
        const cells = Array.from(row.querySelectorAll('td, th'));
        return cells.map(cell => `"${cell.textContent.trim()}"`).join(',');
    }).join('\n');

    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'depenses.csv';
    a.click();
    window.URL.revokeObjectURL(url);
}

// Notifications toast avancées
function showToast(message, type = 'info', duration = 5000) {
    const toastContainer = document.getElementById('toast-container') || createToastContainer();

    const toastId = 'toast-' + Date.now();
    const iconMap = {
        'success': 'bi-check-circle-fill',
        'error': 'bi-exclamation-triangle-fill',
        'warning': 'bi-exclamation-circle-fill',
        'info': 'bi-info-circle-fill'
    };

    const colorMap = {
        'success': 'text-success',
        'error': 'text-danger',
        'warning': 'text-warning',
        'info': 'text-info'
    };

    const toastHtml = `
        <div id="${toastId}" class="toast" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="toast-header">
                <i class="bi ${iconMap[type]} ${colorMap[type]} me-2"></i>
                <strong class="me-auto">MonBudget</strong>
                <small class="text-muted">maintenant</small>
                <button type="button" class="btn-close" data-bs-dismiss="toast"></button>
            </div>
            <div class="toast-body">
                ${message}
            </div>
        </div>
    `;

    toastContainer.insertAdjacentHTML('beforeend', toastHtml);

    const toastElement = document.getElementById(toastId);
    const toast = new bootstrap.Toast(toastElement, {
        autohide: true,
        delay: duration
    });

    toast.show();

    // Auto-remove after duration
    setTimeout(() => {
        if (toastElement && toastElement.parentNode) {
            toastElement.parentNode.removeChild(toastElement);
        }
    }, duration + 1000);
}

function createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toast-container';
    container.className = 'toast-container position-fixed top-0 end-0 p-3';
    container.style.zIndex = '1050';
    document.body.appendChild(container);
    return container;
}

// Compteurs animés
function animateCounter(element, start, end, duration = 2000) {
    const startTime = performance.now();
    const isNumber = typeof end === 'number';

    function updateCounter(currentTime) {
        const elapsed = currentTime - startTime;
        const progress = Math.min(elapsed / duration, 1);

        const current = start + (end - start) * easeOutCubic(progress);

        if (isNumber) {
            element.textContent = Math.floor(current).toLocaleString();
        } else {
            element.textContent = end;
        }

        if (progress < 1) {
            requestAnimationFrame(updateCounter);
        }
    }

    requestAnimationFrame(updateCounter);
}

function easeOutCubic(t) {
    return 1 - Math.pow(1 - t, 3);
}

// Validation de formulaire en temps réel
function initializeRealTimeValidation() {
    const forms = document.querySelectorAll('form');

    forms.forEach(form => {
        const inputs = form.querySelectorAll('input, select, textarea');

        inputs.forEach(input => {
            input.addEventListener('blur', function() {
                validateField(this);
            });

            input.addEventListener('input', function() {
                if (this.classList.contains('is-invalid')) {
                    validateField(this);
                }
            });
        });
    });
}

function validateField(field) {
    const value = field.value.trim();
    let isValid = true;
    let message = '';

    // Validation basique
    if (field.hasAttribute('required') && !value) {
        isValid = false;
        message = 'Ce champ est obligatoire';
    } else if (field.type === 'email' && value && !isValidEmail(value)) {
        isValid = false;
        message = 'Veuillez entrer une adresse email valide';
    } else if (field.type === 'number' && value && isNaN(value)) {
        isValid = false;
        message = 'Veuillez entrer un nombre valide';
    }

    // Mise à jour visuelle
    field.classList.remove('is-valid', 'is-invalid');
    field.classList.add(isValid ? 'is-valid' : 'is-invalid');

    // Message d'erreur
    let feedback = field.parentNode.querySelector('.invalid-feedback');
    if (!isValid && message) {
        if (!feedback) {
            feedback = document.createElement('div');
            feedback.className = 'invalid-feedback';
            field.parentNode.appendChild(feedback);
        }
        feedback.textContent = message;
    } else if (feedback) {
        feedback.remove();
    }

    return isValid;
}

function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

// Gestion des états de chargement
function showLoading(element) {
    if (element.tagName === 'BUTTON') {
        element.classList.add('btn-loading');
        element.disabled = true;
    } else {
        element.classList.add('loading');
    }
}

function hideLoading(element) {
    if (element.tagName === 'BUTTON') {
        element.classList.remove('btn-loading');
        element.disabled = false;
    } else {
        element.classList.remove('loading');
    }
}

// Auto-save amélioré
function initializeAdvancedAutoSave() {
    const forms = document.querySelectorAll('form[data-autosave]');

    forms.forEach(form => {
        const inputs = form.querySelectorAll('input, select, textarea');
        let saveTimeout;

        inputs.forEach(input => {
            input.addEventListener('input', function() {
                clearTimeout(saveTimeout);
                saveTimeout = setTimeout(() => {
                    saveFormData(form);
                    showToast('Données sauvegardées automatiquement', 'info', 2000);
                }, 2000);
            });
        });
    });
}

// Raccourcis clavier avancés
document.addEventListener('keydown', function(e) {
    // Ctrl + N : Nouvelle dépense
    if (e.ctrlKey && e.key === 'n') {
        e.preventDefault();
        const addButton = document.querySelector('a[href*="ajout_depense"]');
        if (addButton) {
            addButton.click();
        }
    }

    // Ctrl + S : Sauvegarder (si dans un formulaire)
    if (e.ctrlKey && e.key === 's') {
        const form = document.querySelector('form');
        if (form) {
            e.preventDefault();
            form.submit();
        }
    }

    // Ctrl + F : Recherche rapide
    if (e.ctrlKey && e.key === 'f') {
        e.preventDefault();
        const searchInput = document.querySelector('input[type="search"], input[placeholder*="recherche" i]');
        if (searchInput) {
            searchInput.focus();
        }
    }

    // Échap : Fermer les modales
    if (e.key === 'Escape') {
        const modals = document.querySelectorAll('.modal.show');
        modals.forEach(modal => {
            const bsModal = bootstrap.Modal.getInstance(modal);
            if (bsModal) {
                bsModal.hide();
            }
        });

        // Fermer les toasts
        const toasts = document.querySelectorAll('.toast.show');
        toasts.forEach(toast => {
            const bsToast = bootstrap.Toast.getInstance(toast);
            if (bsToast) {
                bsToast.hide();
            }
        });
    }
});

// Initialisation complète
document.addEventListener('DOMContentLoaded', function() {
    // Initialiser tous les composants
    initializeDarkMode();
    initializeTooltips();
    initializeFormValidation();
    initializeAutoSave();
    initializeCharts();
    initializeRealTimeValidation();
    initializeAdvancedAutoSave();
    animateCards();

    // Animer les compteurs
    const statNumbers = document.querySelectorAll('.stat-number');
    statNumbers.forEach(element => {
        const finalValue = parseFloat(element.textContent.replace(/[^\d.]/g, ''));
        if (!isNaN(finalValue)) {
            element.textContent = '0';
            animateCounter(element, 0, finalValue);
        }
    });

    // Ajouter des classes d'animation aux cartes
    const cards = document.querySelectorAll('.card');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
        card.classList.add('animate-slide-up');
    });

    console.log('MonBudget - Application initialisée avec succès! 🚀');
});