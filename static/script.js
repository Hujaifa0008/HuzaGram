// Like Button
async function likePost(id, button) {

    const response = await fetch("/like/" + id, {
        method: "POST"
    });

    const data = await response.json();

    document.getElementById("likes" + id).innerText = data.likes;

    if (data.liked) {
        button.innerHTML = "❤️";
    } else {
        button.innerHTML = "🤍";
    }
}

// Search Users
async function searchUser() {

    let text = document.getElementById("searchInput").value;

    let results = document.getElementById("results");

    if (text === "") {
        results.innerHTML = "";
        return;
    }

    let response = await fetch("/search?q=" + text);

    let users = await response.json();

    results.innerHTML = "";

    users.forEach(function(user) {

        results.innerHTML += `
            <div onclick="selectUser('${user}')">
                ${user}
            </div>
        `;

    });

}

// Select User
function selectUser(name) {

    document.getElementById("searchInput").value = name;

    document.getElementById("results").innerHTML = "";

}

// Comment
function commentPost() {

    let comment = prompt("Write your comment:");

    if (comment !== null && comment.trim() !== "") {
        alert("✅ Comment added:\n\n" + comment);
    }

}

// Share
function sharePost() {

    alert("📤 Post shared successfully!");

}

// Save Button
document.addEventListener("DOMContentLoaded", function () {

    let buttons = document.querySelectorAll(".save");

    buttons.forEach(function(button){

        let saved = false;

        button.addEventListener("click", function(){

            if(saved){

                button.innerHTML="🔖";
                saved=false;

            }else{

                button.innerHTML="✅";
                saved=true;

            }

        });

    });

});