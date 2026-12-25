// Shows a success message when an "Order now" button is clicked.

document.addEventListener("DOMContentLoaded", () => {
    const orderButtons = document.querySelectorAll(".order-button");
    const message = document.getElementById("order-message");
    let timer;

    orderButtons.forEach((button) => {
        button.addEventListener("click", () => {
            message.textContent = `Order successful! ${button.dataset.name}`;
            message.classList.add("show");

            // Hide the message after 3 seconds
            clearTimeout(timer);
            timer = setTimeout(() => {
                message.classList.remove("show");
            }, 3000);
        });
    });
});
