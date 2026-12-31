frappe.pages["kunyo-ecommerce-analytics"].on_page_load =
function(wrapper) {
    const page = frappe.ui.make_app_page({
        parent: wrapper,
        title: __("Kunyo Ecommerce Analytics"),
        single_column: true
    });

    const allowedUsers = [
        "Administrator",
        "admin@example.invalid",
        "developer@example.invalid"
    ];

    if (!allowedUsers.includes(frappe.session.user)) {
        $("<div>")
            .addClass("alert alert-warning")
            .text(__("Dashboard access denied."))
            .appendTo(page.main);
        return;
    }

    const container = $("<div>")
        .css({
            width: "100%",
            overflow: "hidden",
            background: "#f8fafc",
            borderRadius: "12px"
        })
        .appendTo(page.main);

    const frame = document.createElement("iframe");

    frame.title = "Kunyo Ecommerce Analytics";

    frame.src =
        "/api/method/deskgoo_ecommerce.api.kunyo_analytics"
        + ".dashboard_view.get_dashboard_html";

    frame.setAttribute(
        "sandbox",
        "allow-scripts allow-same-origin allow-downloads"
    );

    frame.setAttribute("referrerpolicy", "same-origin");

    Object.assign(frame.style, {
        width: "100%",
        height: "calc(100vh - 80px)",
        minHeight: "0",
        border: "0",
        display: "block"
    });

    container[0].appendChild(frame);


    // KUNYO RESPONSIVE VIEWPORT HEIGHT
    function resizeDashboard() {
        if (!frame.isConnected || !frame.getClientRects().length) {
            return;
        }

        const viewportHeight =
            document.documentElement.clientHeight;

        const top = frame.getBoundingClientRect().top;

        const available = Math.max(
            240,
            Math.floor(viewportHeight - top - 8)
        );

        frame.style.height = available + "px";
    }

    window.addEventListener("resize", resizeDashboard);

    frame.addEventListener("load", resizeDashboard);

    $(wrapper).on("show", function() {
        requestAnimationFrame(resizeDashboard);
    });

    requestAnimationFrame(resizeDashboard);

    wrapper.kunyo_analytics_frame = frame;
};
