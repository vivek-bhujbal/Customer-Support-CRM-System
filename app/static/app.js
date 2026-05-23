async function loadTickets() {

    const search =
        document.getElementById("search").value;

    const response =
        await fetch(
            "/api/tickets?search=" + search
        );

    const tickets =
        await response.json();

    const div =
        document.getElementById("tickets");

    div.innerHTML = "";

    tickets.forEach(ticket => {

        let statusColor = "";

        if (ticket.status === "Open") {
            statusColor =
                "bg-red-100 text-red-700";
        }
        else if (
            ticket.status === "In Progress"
        ) {
            statusColor =
                "bg-yellow-100 text-yellow-700";
        }
        else {
            statusColor =
                "bg-green-100 text-green-700";
        }

        div.innerHTML += `
            <a href="/detail/${ticket.ticket_id}">
                <div class="
                    bg-white
                    rounded-xl
                    shadow-md
                    hover:shadow-xl
                    transition
                    duration-300
                    p-5
                    border
                    hover:border-blue-400
                    cursor-pointer
                ">

                    <!-- Ticket Header -->
                    <div class="
                        flex
                        justify-between
                        items-start
                        mb-4
                    ">

                        <div>
                            <h3 class="
                                text-lg
                                font-bold
                                text-gray-800
                            ">
                                ${ticket.subject}
                            </h3>

                            <p class="
                                text-sm
                                text-gray-500
                            ">
                                ${ticket.ticket_id}
                            </p>
                        </div>

                        <span class="
                            px-3
                            py-1
                            rounded-full
                            text-xs
                            font-semibold
                            ${statusColor}
                        ">
                            ${ticket.status}
                        </span>

                    </div>

                    <!-- Customer -->
                    <div class="mb-3">
                        <p class="
                            text-gray-700
                            font-medium
                        ">
                            👤 ${ticket.customer_name}
                        </p>
                    </div>

                    <!-- Footer -->
                    <div class="
                        border-t
                        pt-3
                        flex
                        justify-between
                        text-sm
                        text-gray-500
                    ">
                        <span>
                            View Details →
                        </span>

                        <span>
                            CRM Ticket
                        </span>
                    </div>

                </div>
            </a>
        `;
    });

    if (tickets.length === 0) {
        div.innerHTML = `
            <div class="
                col-span-full
                text-center
                text-gray-500
                py-10
            ">
                No tickets found.
            </div>
        `;
    }
}

loadTickets();