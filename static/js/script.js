// NAVBAR SCROLL EFFECT

const navbar =
document.getElementById('navbar');

window.addEventListener('scroll', () => {

    if(window.scrollY > 50){

        navbar.classList.add('scrolled');

    }else{

        navbar.classList.remove('scrolled');
    }
});


// MOBILE MENU

const menuToggle =
document.getElementById('menu-toggle');

const navLinks =
document.getElementById('nav-links');

menuToggle.addEventListener('click', () => {

    navLinks.classList.toggle('active');
});


// SCROLL ANIMATION

const reveals =
document.querySelectorAll('.fade-up');

window.addEventListener('scroll', () => {

    reveals.forEach(reveal => {

        const windowHeight =
        window.innerHeight;

        const revealTop =
        reveal.getBoundingClientRect().top;

        const revealPoint = 100;

        if(revealTop < windowHeight - revealPoint){

            reveal.classList.add('active');
        }
    });
});