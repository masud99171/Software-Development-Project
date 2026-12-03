let selectedDrinks = [];

fetch("https://www.thecocktaildb.com/api/json/v1/1/search.php?f=a")
    .then(res => res.json())
    .then(data => {
        displaydrinks(data.drinks);
        // console.log(data.drinks);
    })
    .catch((err) => {
        console.log(err);
    });

const displaydrinks = ((drinks) => {
    const container = document.getElementById("drinks-container");
    container.innerHTML = "";

    drinks.forEach(drink => {
        const div = document.createElement("div");
        div.classList.add("col-md-4");
        div.innerHTML = `
        <div class="card h-100 p-2">
            <img src="${drink.strDrinkThumb}" class="card-img-top" alt="drink"> 
            <div class="card-body">
                <h5>${drink.strDrink}</h5>
                <p>Category: ${drink.strCategory}</p>
                <p>${drink.strInstructions.slice(0, 15)}...</p>
                <button class="btn btn-success btn-sm add-btn">Add to card</button>
                <button data-id="${drink.idDrink}" class="btn btn-info btn-sm details-btn">Details</button>
            </div>
        </div>
    `;
        container.appendChild(div);
    });


    const alladdbtns = document.getElementsByClassName("add-btn");
    for (const btn of alladdbtns) {
        btn.addEventListener("click", (element) => {
            console.log(element.target);

            const card = element.target.parentNode.parentNode;
            const d_name = card.querySelector("h5").innerText;
            const d_img = card.querySelector("img").src;
            if (selectedDrinks.length >= 7) {
                alert("You cannot add more than 7 drinks!");
                return;
            }

            if (selectedDrinks.includes(d_name)) {
                alert("Already Selected!");
                return;
            }
            selectedDrinks.push(d_name);

            document.getElementById("cart-count").innerText = selectedDrinks.length;

            const cartList = document.getElementById("cart-list");
            const div = document.createElement("div");
            div.classList.add("d-flex", "align-items-center", "gap-2", "mb-2");
            div.innerHTML = `
            <span>${selectedDrinks.length}.</span>
            <img src="${d_img}" class="rounded-circle" style="width: 40px; height: 40px; object-fit: cover;" alt="drink">
            <span>${d_name}</span>
            `;

            cartList.appendChild(div);
            element.target.innerText = "Already Selected";
            element.target.classList.remove("btn-success");
            element.target.classList.add("btn-secondary");
        });


    }

    const alldetailsbtns = document.getElementsByClassName("details-btn");
    for (const btn of alldetailsbtns) {
        btn.addEventListener("click", (element) => {
            const drinkid = element.target.getAttribute("data-id");
            fetch(`https://www.thecocktaildb.com/api/json/v1/1/lookup.php?i=${drinkid}`)
                .then(res => res.json())
                .then(data => {
                    const drink = data.drinks[0];


                    document.getElementById("modal-title").innerText = drink.strDrink;
                    document.getElementById("modal-body").innerHTML = `
                    <img src="${drink.strDrinkThumb}" class="img-fluid rounded mb-3" alt="drink">
                    <p><strong>1. Category:</strong> ${drink.strCategory}</p>
                    <p><strong>2. Alcoholic:</strong> ${drink.strAlcoholic}</p>
                    <p><strong>3. Glass Type:</strong> ${drink.strGlass}</p>
                    <p><strong>4. Main Ingredient:</strong> ${drink.strIngredient1}</p>
                    <p><strong>5. Instructions:</strong> ${drink.strInstructions}</p>
                `;
                    const myModal = new bootstrap.Modal(document.getElementById("drinkModal"));
                    myModal.show();

                })
                .catch((err) => {
                    console.log(err);
                });
        })
    }



});


document.getElementById("search-btn").addEventListener("click", () => {
    const text = document.getElementById("search-input").value;
    fetch(`https://www.thecocktaildb.com/api/json/v1/1/search.php?s=${text}`)
        .then(res => res.json())
        .then(data => {
            const container = document.getElementById("drinks-container");
            if (data.drinks === null) {
                container.innerHTML = `<h3 class="text-danger text-center mt-4">Not Found!</h3>`;
            }
            else {
                displaydrinks(data.drinks);
            }
        })
        .catch((err) => {
            console.log(err);
        });
});



