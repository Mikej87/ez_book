document.addEventListener('DOMContentLoaded', () => {
    // 1. Navbar background transition on scroll
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                navbar.style.backgroundColor = 'rgba(33, 37, 41, 0.95)';
                navbar.style.transition = 'background-color 0.3s ease';
            } else {
                navbar.style.backgroundColor = 'rgba(0, 0, 0, 0.5)';
            }
        });
    }

    // 2. Booking Form UX: Prevent double-submissions while allowing Django POST
    const bookingForm = document.getElementById('reservation-create-form');
    if (bookingForm) {
        bookingForm.addEventListener('submit', () => {
            const submitBtn = bookingForm.querySelector('button[type="submit"], .btn-primary');
            if (submitBtn) {
                submitBtn.innerText = 'Booking...';
                submitBtn.disabled = true;
            }
            // Do NOT call e.preventDefault() so Django processes the POST and saves to DB
        });
    }

    // 3. Smooth scroll for same-page anchor links
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', function (e) {
            if (this.hash !== "" && this.pathname === window.location.pathname) {
                const targetElement = document.querySelector(this.hash);
                if (targetElement) {
                    e.preventDefault();
                    targetElement.scrollIntoView({
                        behavior: 'smooth'
                    });
                }
            }
        });
    });

    // 4. Auto-dismiss Django flash messages after 5 seconds
    const alerts = document.querySelectorAll('.alert-dismissible');
    alerts.forEach(alert => {
        setTimeout(() => {
            if (typeof bootstrap !== 'undefined') {
                const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
                bsAlert.close();
            }
        }, 5000);
    });
});