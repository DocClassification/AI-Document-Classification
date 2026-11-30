const form = document.getElementById('contact-form');

form.addEventListener("submit", handleSubmit);
function handleSubmit(event){
    event.preventDefault();
    const name= document.getElementById('name').value
    const email= document.getElementById('email').value
    const message= document.getElementById('message').value

    alert(`Thank you ${name} for contacting us. We will get back to you as soon as possible`);
}
