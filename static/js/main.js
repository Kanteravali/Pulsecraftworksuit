// Modal Functions
function openDemoModal() {
    document.getElementById('demoModal').style.display = 'flex';
    document.body.style.overflow = 'hidden';
}

function closeDemoModal() {
    document.getElementById('demoModal').style.display = 'none';
    document.body.style.overflow = 'auto';
}

function openTrialModal() {
    document.getElementById('trialModal').style.display = 'flex';
    document.body.style.overflow = 'hidden';
}

function closeTrialModal() {
    document.getElementById('trialModal').style.display = 'none';
    document.body.style.overflow = 'auto';
}

// Close modals when clicking outside
window.onclick = function(event) {
    const demoModal = document.getElementById('demoModal');
    const trialModal = document.getElementById('trialModal');
    
    if (event.target === demoModal) {
        closeDemoModal();
    }
    if (event.target === trialModal) {
        closeTrialModal();
    }
}

// Close modals with Escape key
document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
        closeDemoModal();
        closeTrialModal();
    }
});

// Form Handling with Django
document.addEventListener('DOMContentLoaded', function() {
    // Demo Form
    const demoForm = document.getElementById('demoForm');
    if (demoForm) {
        demoForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            
            fetch('/book-demo/', {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                }
            })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'success') {
                    document.getElementById('demoSuccess').style.display = 'block';
                    setTimeout(() => {
                        demoForm.reset();
                        document.getElementById('demoSuccess').style.display = 'none';
                        closeDemoModal();
                    }, 3000);
                }
            })
            .catch(error => console.error('Error:', error));
        });
    }

    // Trial Form
    const trialForm = document.getElementById('trialForm');
    if (trialForm) {
        trialForm.addEventListener('submit', function(e) {
            e.preventDefault();
            
            const formData = new FormData(this);
            
            fetch('/start-trial/', {
                method: 'POST',
                body: formData,
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                }
            })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'success') {
                    document.getElementById('trialSuccess').style.display = 'block';
                    setTimeout(() => {
                        trialForm.reset();
                        document.getElementById('trialSuccess').style.display = 'none';
                        closeTrialModal();
                    }, 3000);
                }
            })
            .catch(error => console.error('Error:', error));
        });
    }
});