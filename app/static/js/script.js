document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("greeting-form");
    if (form) {
        form.addEventListener("submit", (e) => {
            const nameInput = document.getElementById("name");
            if (nameInput) {
                console.log("Submitting greeting form for name:", nameInput.value);
            }
        });
    }
});
