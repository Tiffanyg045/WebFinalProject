let light = true; //true for light, false for dark
console.log("new test script");

function darkLightMode(){
    console.log("func");
    if(light === true){ //swap to dark mode
        console.log("if");
        document.getElementById("darkLightIcon").className = "bi bi-brightness-high-fill text-light";//change icon
        document.getElementById("backgroundContainer").className = "bg-secondary";

        //need to do the cards this way or will only apply to the first one
        //using this to change everything just reassign the value
        let allItems = document.querySelectorAll(".cardOutput.container-fluid");

        //card backgrounds to dark
        allItems.forEach((element) => {
            element.classList.remove("bg-light");
            element.classList.add("bg-dark");
        });

        //text from dark to light
        allItems = document.querySelectorAll(".performerName, .date.text-end, .time.text-end");

        allItems.forEach((element) => {
            element.classList.remove("text-dark");
            element.classList.add("text-light");
        });

        //ticketlink button recolor
        allItems = document.querySelectorAll(".ticketButton.rounded-3, .save-note-btn.note.rounded-3");

        allItems.forEach((element) => {
            element.classList.remove("bg-light");
            element.classList.add("bg-secondary");
            element.classList.remove("text-primary");
            element.classList.add("text-light");
        });

    } else{//swap to light mode
        console.log("else");
        document.getElementById("darkLightIcon").className = "bi bi-moon-fill text-light";//change icon
        document.getElementById("backgroundContainer").className = "bg-light";

        let allItems = document.querySelectorAll(".cardOutput.container-fluid");
        allItems.forEach((element) => {
            element.classList.remove("bg-dark");
            element.classList.add("bg-light");
        });

        //text from light to dark
        allItems = document.querySelectorAll(".performerName, .date.text-end, .time.text-end");

        allItems.forEach((element) => {
            element.classList.remove("text-light");
            element.classList.add("text-dark");
        });

        //ticketlink button recolor
        allItems = document.querySelectorAll(".ticketButton.rounded-3, .save-note-btn.note.rounded-3");

        allItems.forEach((element) => {
            element.classList.remove("bg-secondary");
            element.classList.add("bg-light");
            element.classList.remove("text-light");
            element.classList.add("text-primary");
        });
    }

    //reassign light to opposite
    light = !light;
}

document.addEventListener("DOMContentLoaded", function() {

    document.querySelectorAll(".favoritebutton").forEach(button => {

        button.addEventListener("click", function() {

        const eventid = this.dataset.eventid;
        const icon = document.getElementById(`favorite-icon-${eventid}`);

        if (icon.classList.contains("bi-suit-heart")) {
            icon.classList.remove("bi-suit-heart");
            icon.classList.add("bi-suit-heart-fill");
        }
        else {
            icon.classList.remove("bi-suit-heart-fill");
            icon.classList.add("bi-suit-heart");
        }

        console.log("event id:", eventid);

        const csrfToken = document.querySelector("[name=csrfmiddlewaretoken]").value;

            fetch("/favorites", {
                method: "POST",
                headers: {
                    "X-CSRFToken": csrfToken,
                },
                body: new URLSearchParams({ eventid: eventid }),
            });
        });

    });

});

document.addEventListener("click", function (e) {
    const button = e.target.closest(".save-note-btn");
    if (!button) return;

    e.preventDefault();

    const form = button.closest("form");
    const eventId = button.dataset.eventid;
    const noteText = form.querySelector("textarea[name='userTextInput']").value;
    const csrfToken = form.querySelector("input[name='csrfmiddlewaretoken']").value;

    const formData = new FormData();
    formData.append("eventid", eventId);
    formData.append("note", noteText);

    fetch("/notes", {
        method: "POST",
        headers: {
            "X-CSRFToken": csrfToken
        },
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        //use this to show the user they actually saved and clicked the button
        if (data.success) {
            button.textContent = "Saved!";
        }
    })
});