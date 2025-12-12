// ECOFOR Market - Main JavaScript

document.addEventListener('DOMContentLoaded', function () {
    console.log('ECOFOR Market loaded successfully!');

    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
});
