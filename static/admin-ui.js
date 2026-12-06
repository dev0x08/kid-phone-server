/* UI only: no network requests, no data collection, no form interception. */
document.addEventListener("DOMContentLoaded", function () {
    var path = window.location.pathname;
    var main = document.querySelector("main");
    if (main) {
        main.id = "main-content";
        main.tabIndex = -1;
    }
    document.querySelectorAll(".bottom-nav-item").forEach(function (item) {
        var pattern = item.getAttribute("data-match");
        if (pattern && new RegExp(pattern).test(path)) {
            item.classList.add("active");
            item.setAttribute("aria-current", "page");
        }
    });
    document.querySelectorAll("main table").forEach(function (table) {
        var wrapper = table.closest(".table-wrap");
        if (!wrapper) {
            wrapper = document.createElement("div");
            wrapper.className = "table-wrap";
            table.parentNode.insertBefore(wrapper, table);
            wrapper.appendChild(table);
        }
        wrapper.setAttribute("tabindex", "0");
        wrapper.setAttribute("role", "region");
        wrapper.setAttribute("aria-label", "Bảng dữ liệu có thể cuộn ngang");
    });
    document.querySelectorAll("[data-list-search]").forEach(function (input) {
        var list = document.getElementById(input.getAttribute("data-list-search"));
        if (!list) return;
        var empty = document.getElementById(input.getAttribute("data-empty-result"));
        function search() {
            var query = input.value.trim().toLocaleLowerCase("vi");
            var found = 0;
            list.querySelectorAll(".device-card").forEach(function (card) {
                card.hidden = !card.textContent.toLocaleLowerCase("vi").includes(query);
                if (!card.hidden) found++;
            });
            if (empty) empty.hidden = found !== 0;
        }
        input.addEventListener("input", search);
        search();
    });
    document.querySelectorAll("[data-password-toggle]").forEach(function (button) {
        var input = document.getElementById(button.getAttribute("data-password-toggle"));
        if (!input) return;
        button.hidden = false;
        button.addEventListener("click", function () {
            var show = input.type === "password";
            input.type = show ? "text" : "password";
            button.textContent = show ? "Ẩn" : "Hiện";
            button.setAttribute("aria-pressed", String(show));
        });
    });
});
