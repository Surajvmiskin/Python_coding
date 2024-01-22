document.addEventListener('DOMContentLoaded', (event) => {
    const sections = document.querySelectorAll('section');
    sections.forEach((section, index) => {
        section.addEventListener('click', () => {
            alert(`You clicked on section ${index + 1}`);
        });
    });

    const footer = document.querySelector('footer p');
    footer.addEventListener('mouseover', () => {
        footer.style.color = 'red';
    });

    footer.addEventListener('mouseout', () => {
        footer.style.color = '#666';
    });
});