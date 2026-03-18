document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.hero-title .title-line').forEach((el, i) => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        el.style.transition = `opacity 0.5s ease ${i * 0.1 + 0.1}s, transform 0.5s ease ${i * 0.1 + 0.1}s`;
        requestAnimationFrame(() => {
            el.style.opacity = '1';
            el.style.transform = 'translateY(0)';
        });
    });
});