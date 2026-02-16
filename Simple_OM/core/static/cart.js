document.addEventListener("DOMContentLoaded", () => {
    const buttons = document.querySelectorAll(".product-card button");

    buttons.forEach(btn => {
        btn.addEventListener("click", (e) => {
            const ok = confirm("Are you sure you want to remove this item?");
            if (!ok) e.preventDefault();
        });
    });
});
