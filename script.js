const reveals = document.querySelectorAll('.reveal');
const obs = new IntersectionObserver((entries) => {
  entries.forEach((e,i) => {
    if(e.isIntersecting){ setTimeout(()=>e.target.classList.add('visible'),i*70); obs.unobserve(e.target); }
  });
},{threshold:0.1});
reveals.forEach(el=>obs.observe(el));
document.querySelectorAll('.pillar,.need-card,.ingr-card,.coming-card').forEach((el,i)=>{el.style.transitionDelay=(i*.07)+'s'});
