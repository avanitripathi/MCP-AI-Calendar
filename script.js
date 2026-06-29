const eventsColumn = document.getElementById("events-column");
let currentDate = new Date();
const weekday = document.getElementById("weekday");

weekday.textContent =
    currentDate
        .toLocaleDateString(
            "en-US",
            { weekday: "short" }
        )
        .toUpperCase();


console.log("NEW SCRIPT LOADED");
console.log(currentDate);

const dateHeader = document.getElementById("current-date");

dateHeader.textContent =
    currentDate.toLocaleDateString(
        "en-US",
        {
            month: "long",
            day: "numeric",
            year: "numeric"
        }
    );

fetch("events.json")
    .then(response => response.json())
    .then(events => {

        const selectedDate =
            currentDate.toISOString().split("T")[0];

        events.forEach(event => {

            if (event.date !== selectedDate) {
                return;
            }

            const card = document.createElement("div");

            card.className = "event";

            card.style.background = event.color;

            const [hour, minute] = event.time.split(":").map(Number);

            const startHour = 8;
            const pixelsPerHour = 80;

            const top =
                ((hour - startHour) * pixelsPerHour) +
                (minute / 60) * pixelsPerHour;

            card.style.top = `${top}px`;

            card.innerHTML = `
                <strong>${event.title}</strong>
                <small>${event.time}</small>
            `;

            eventsColumn.appendChild(card);

        });

    });