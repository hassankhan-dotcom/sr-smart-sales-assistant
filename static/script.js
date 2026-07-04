document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");
    const input = document.querySelector("input");
    const button = document.querySelector("button");

    input.focus();

    form.addEventListener("submit", function () {

        button.innerText = "Thinking...";
        button.disabled = true;

    });

});