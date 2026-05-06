document.addEventListener('DOMContentLoaded', () => {
    // Auto-hide flash messages after 3 seconds
    const flashMessages = document.querySelectorAll('.flash');
    if (flashMessages.length > 0) {
        setTimeout(() => {
            flashMessages.forEach(msg => {
                msg.style.opacity = '0';
                msg.style.transition = 'opacity 0.5s ease';
                setTimeout(() => msg.remove(), 500);
            });
        }, 3000);
    }

    // Add physical button click effects to side buttons
    const sideButtons = document.querySelectorAll('.side-btn');
    sideButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            // Give a small visual feedback
            btn.style.transform = 'scale(0.9) translateY(2px)';
            btn.style.background = '#00f3ff';
            
            setTimeout(() => {
                btn.style.transform = '';
                btn.style.background = '';
            }, 100);
        });
    });

    // Make layout transition smoother
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', () => {
            document.querySelector('.screen-content').style.opacity = '0.5';
        });
    });
});
