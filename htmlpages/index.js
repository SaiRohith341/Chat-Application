let navbars=document.querySelector('.navbars1')
let navbar=document.querySelector('.navbar')
let btn=document.querySelector('button')
let ctnr=document.querySelector('.container')

navbars.addEventListener('click',(e)=>{
    e.preventDefault()
    navbar.classList.remove('navbar')
   navbar.classList.add('navbar-hover')
})
btn.addEventListener('click',(e)=>{
     let createDiv=document.createElement('div')
     createDiv.classList.add('newDiv')
     ctnr.appendChild(createDiv)
     ctnr.classList.remove('.container')
     ctnr.classList.add('ctnr2')
    createDiv.innerHTML="💬 Friendly & Simple";
    createDiv.innerHTML="👋 Welcome to Chat’s App! Connect, share, and chat with ease — because every conversation starts here. ⚡ Modern & Energetic";
    createDiv.innerHTML="🚀 Welcome to Chat’s App — where conversations come alive! Start chatting instantly and stay connected anytime, anywhere.🌙 Minimal & Professional"
})
