function scrollToChat(){
    document.getElementById("chat").scrollIntoView({behavior:"smooth"});
}

function closeModal(){
    document.getElementById("successModal").style.display="none";
}

window.onload = function(){
    const params = new URLSearchParams(window.location.search);
    if(params.get("submitted")){
        document.getElementById("successModal").style.display="block";
    }
}
