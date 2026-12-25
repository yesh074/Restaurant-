// Menu filter: shows All, Veg or Non-veg dishes.

// Wait until the page has loaded before looking for elements
document.addEventListener("DOMContentLoaded", () => {
    const buttons = document.querySelectorAll("[data-filter]");
    const cards = document.querySelectorAll(".food");

    buttons.forEach((button) => {
        button.addEventListener("click", () => {
            // Highlight only the button that was clicked
            buttons.forEach((otherButton) => {
                otherButton.classList.remove("active");
            });
            button.classList.add("active");

            const filter = button.dataset.filter;

            // Show the matching dishes and hide the others
            cards.forEach((card) => {
                const isMatch = filter === "all" || card.dataset.category === filter;
                card.style.display = isMatch ? "" : "none";
            });
        });
    });
});
