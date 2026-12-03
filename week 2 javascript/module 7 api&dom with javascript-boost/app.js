// const allBox = document.getElementsByClassName("box");

// for (let i = 0; i < allBox.length; i++) {
//     const element = allBox[i];
//     element.style.backgroundColor = "green";
//     if(element.innerText == 'box-5')
//         element.style.backgroundColor = "red";
// }


// document.getElementById("h").addEventListener("click", (event) =>{
//     console.log("hello booxxx,,,kemon acho ???");
// })



// const hs = (event) =>{
//     // console.log("hello boxxxx er baccha")

// }

document.getElementById("h").addEventListener
    ("click", (event) => {
        const input_val = document.getElementById("serch-box").value;
        const container = document.getElementById("comment-container");
        const p = document.createElement("p");
        p.classList.add("child");
        p.innerText = input_val;

        container.appendChild(p);
        document.getElementById("serch-box").value = "";

        const allcomments = document.getElementsByClassName("child");

        for (const i of allcomments) {
            i.addEventListener("click", (e) => {
                console.log(e.target.parentNode.removeChild(i));
            })
        }

    });

fetch("https://jsonplaceholder.typicode.com/users")
    .then(rec => rec.json())
    .then(data => {
        display(data)
    })

    .catch((err) => {
        console.log(err);
    });


const display = (userdata) => {
    const container = document.getElementById
        ("userdata-container");

    userdata.forEach(user => {
        const div = document.createElement("div");
        div.classList.add("user")
        div.innerHTML = `
        <h4>title</h4>
        <p> description</p>
        <button> datails</button>
        
        `
        container.appendChild(div)

    });
}