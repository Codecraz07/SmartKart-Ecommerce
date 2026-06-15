

const otpTab=document.getElementById("otpTab");
const passTab=document.getElementById("passTab");

const otpForm=document.getElementById("otpForm");
const passwordForm=document.getElementById("passwordForm");

otpTab.onclick=function(){

otpForm.style.display="block";
passwordForm.style.display="none";

otpTab.classList.add("active");
passTab.classList.remove("active");

}

passTab.onclick=function(){

otpForm.style.display="none";
passwordForm.style.display="block";

passTab.classList.add("active");
otpTab.classList.remove("active");

}
function toggleCategory(){

    document
    .getElementById("categoryDropdown")
    .classList.toggle("show");

}

window.onclick = function(event){

    if(!event.target.closest('.category-wrapper')){

        document
        .getElementById("categoryDropdown")
        .classList.remove("show");

    }

}

function searchProduct(){
    alert("Search Working");
}
