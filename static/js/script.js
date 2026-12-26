console.log("Welcome to PrepOra!");


function togglePassword(inputId) {

    const passwordInput = document.getElementById(inputId);

    if (passwordInput.type === "password") {

        passwordInput.type = "text";

    } else {

        passwordInput.type = "password";

    }

}
// PREPORA DARK MODE

const themeToggle = document.getElementById("themeToggle");


// Load saved theme
if (localStorage.getItem("prepora-theme") === "dark") {
    document.body.classList.add("dark-mode");
}


// Toggle theme
if (themeToggle) {

    themeToggle.addEventListener("click", function () {

        document.body.classList.toggle("dark-mode");

        const isDark = document.body.classList.contains("dark-mode");

        localStorage.setItem(
            "prepora-theme",
            isDark ? "dark" : "light"
        );

        themeToggle.innerHTML = isDark
            ? '<i data-lucide="sun"></i>'
            : '<i data-lucide="moon"></i>';

        lucide.createIcons();

    });

}