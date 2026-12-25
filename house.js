{
const text={water:'Cold and hot lines to every tap, tub and appliance.',drain:'Drains, the main stack and vent, and a backwater valve that helps keep sewer water out.',gas:'Gas lines sized for the furnace, water heater and stove.',heat:'The furnace and water heater that keep the house warm.'};
const house=document.querySelector('.house'),say=document.getElementById('say'),btns=[...document.querySelectorAll('.pick button')];
for(const b of btns)b.addEventListener('click',()=>{const on=b.getAttribute('aria-pressed')!=='true';for(const x of btns)x.setAttribute('aria-pressed',String(on&&x===b));if(on)house.dataset.on=b.dataset.s;else delete house.dataset.on;say.textContent=on?text[b.dataset.s]:'Pick a system to trace it through the house.'});
}
