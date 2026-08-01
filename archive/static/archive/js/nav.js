document.addEventListener('DOMContentLoaded', function () {
    const toggleButton = document.getElementById('nav-toggle');
    const navLinks = document.querySelector('.nav-links');
    const nav = document.querySelector('nav');

    toggleButton.addEventListener('click', function () {
        const isOpen = navLinks.classList.toggle('open');
        toggleButton.classList.toggle('open', isOpen);
        nav.classList.toggle('nav-open', isOpen);
        toggleButton.setAttribute('aria-expanded', isOpen);
    });

    nav.addEventListener('click', function (event) {
        if (event.target === nav) {
            navLinks.classList.remove('open');
            toggleButton.classList.remove('open');
            nav.classList.remove('nav-open');
            toggleButton.setAttribute('aria-expanded', false);
        }
    });
});