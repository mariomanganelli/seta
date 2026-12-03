'use strict';
const $=(s,r=document)=>r.querySelector(s);
const $$=(s,r=document)=>[...r.querySelectorAll(s)];

// Mobile navigation works with mouse, keyboard and touch.
const menu=$('.menu-toggle'),nav=$('#main-nav');
menu?.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('is-open',open)});
document.addEventListener('keydown',event=>{if(event.key==='Escape'&&nav?.classList.contains('is-open')){menu.setAttribute('aria-expanded','false');nav.classList.remove('is-open');menu.focus()}});
document.addEventListener('click',event=>{if(nav?.classList.contains('is-open')&&!event.target.closest('.site-header')){menu.setAttribute('aria-expanded','false');nav.classList.remove('is-open')}});

// Catalog: category and search can be combined, including accent-free names.
const normalize=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLocaleLowerCase('it').trim();
const catalog=$('.catalog-grid');
if(catalog){
 let category='Tutti';
 const search=$('#product-search'),cards=$$('.product-card',catalog),count=$('.result-count'),empty=$('.empty-state');
 function update(){const query=normalize(search.value);let visible=0;for(const card of cards){const show=(category==='Tutti'||card.dataset.category===category)&&normalize(card.dataset.name).includes(query);card.hidden=!show;if(show)visible++}count.textContent=`${visible} ${visible===1?'modello':'modelli'}`;empty.hidden=visible!==0}
 $$('.filter-tabs button').forEach(button=>button.addEventListener('click',()=>{category=button.dataset.filter;$$('.filter-tabs button').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));update()}));
 search.addEventListener('input',update);
 $('#reset-filters').addEventListener('click',()=>{category='Tutti';search.value='';$$('.filter-tabs button').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.filter==='Tutti')));update();search.focus()});
 update();
}

// The same accessible modal serves product views and the gallery.
const dialog=$('.lightbox');let lightboxItems=[],lightboxIndex=0,returnFocus=null;
function renderLightbox(){const item=lightboxItems[lightboxIndex];if(!item)return;const image=$('figure img',dialog);image.src=item.src;image.alt=item.alt;$('figcaption',dialog).textContent=`${item.alt} · ${lightboxIndex+1} / ${lightboxItems.length}`;$('.lightbox-prev',dialog).disabled=lightboxItems.length<2;$('.lightbox-next',dialog).disabled=lightboxItems.length<2}
function openLightbox(items,index=0){if(!items.length)return;lightboxItems=items;lightboxIndex=index;returnFocus=document.activeElement;renderLightbox();dialog.showModal();document.body.style.overflow='hidden';$('.lightbox-close',dialog).focus()}
function moveLightbox(delta){lightboxIndex=(lightboxIndex+delta+lightboxItems.length)%lightboxItems.length;renderLightbox()}
$('.lightbox-close',dialog)?.addEventListener('click',()=>dialog.close());
$('.lightbox-prev',dialog)?.addEventListener('click',()=>moveLightbox(-1));
$('.lightbox-next',dialog)?.addEventListener('click',()=>moveLightbox(1));
dialog?.addEventListener('close',()=>{document.body.style.overflow='';returnFocus?.focus()});
dialog?.addEventListener('click',event=>{if(event.target===dialog){const r=dialog.getBoundingClientRect();if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)dialog.close()}});
dialog?.addEventListener('keydown',event=>{if(event.key==='ArrowLeft'){event.preventDefault();moveLightbox(-1)}if(event.key==='ArrowRight'){event.preventDefault();moveLightbox(1)}});

const detailData=$('#product-data');
if(detailData){
 const data=JSON.parse(detailData.textContent);let current=0;
 $$('.product-thumbnail').forEach(button=>button.addEventListener('click',()=>{current=Number(button.dataset.image);const item=data.images[current];const image=$('.detail-zoom>img');image.src=item.src;image.removeAttribute('srcset');image.alt=item.alt;$$('.product-thumbnail').forEach(b=>b.setAttribute('aria-pressed',String(b===button)))}));
 $('[data-detail-zoom]')?.addEventListener('click',()=>openLightbox(data.images,current));
}

const gallery=$('.gallery-grid');
if(gallery){
 const items=$$('.gallery-item',gallery),select=$('#gallery-model'),more=$('.load-gallery');let shown=24;
 function matching(){return items.filter(item=>select.value==='all'||item.dataset.model===select.value)}
 function update(){const matches=matching();const visible=new Set(matches.slice(0,shown));items.forEach(item=>item.hidden=!visible.has(item));more.hidden=matches.length<=shown;$('.gallery-count').textContent=`${matches.length} fotografie · ${Math.min(shown,matches.length)} visualizzate`}
 select.addEventListener('change',()=>{shown=24;update()});more.addEventListener('click',()=>{const previous=shown;shown+=24;update();matching()[previous]?.querySelector('button').focus({preventScroll:true})});
 $$('.gallery-open',gallery).forEach(button=>button.addEventListener('click',()=>{const buttons=matching().map(item=>$('.gallery-open',item));openLightbox(buttons.map(b=>({src:b.dataset.large,alt:b.dataset.alt})),buttons.indexOf(button))}));
 update();
}

const form=$('#contact-form');
if(form){
 const params=new URLSearchParams(location.search);
 for(const field of ['prodotto','oggetto']){const select=form.elements[field],requested=params.get(field);if(requested&&[...select.options].some(option=>option.value===requested))select.value=requested}
 form.addEventListener('submit',event=>{
  event.preventDefault();if(!form.reportValidity())return;
  const data=new FormData(form),model=data.get('prodotto'),subject=`Richiesta SETA — ${model||data.get('oggetto')}`;
  const body=`Buongiorno SETA,\n\n${data.get('messaggio')}\n\nArgomento: ${data.get('oggetto')}${model?'\nProdotto: '+model:''}\n\nNome: ${data.get('nome')}\nAzienda: ${data.get('azienda')||'—'}\nEmail: ${data.get('email')}\nTelefono: ${data.get('telefono')||'—'}`;
  $('#email-preview').value=`Oggetto: ${subject}\n\n${body}`;
  $('#open-email').href=`mailto:segreteria@setasedie.it?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  $('.email-result').hidden=false;$('.email-result').scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth',block:'center'});
 });
 $('#copy-email').addEventListener('click',async()=>{try{await navigator.clipboard.writeText($('#email-preview').value);$('#copy-status').textContent='Testo copiato.'}catch{const field=$('#email-preview');field.focus();field.select();$('#copy-status').textContent='Testo selezionato: premi Ctrl+C oppure usa Copia sul tuo dispositivo.'}});
}

const atlasChair = $('#atlas-chair');
const atlasViews = $('.atlas-views');
if (atlasChair && atlasViews) {
    atlasViews.hidden = false;
    const views = $$('button', atlasViews);
    const selectView = button => {
        if (button.getAttribute('aria-pressed') === 'true') return;
        atlasChair.src = button.dataset.view;
        atlasChair.alt = button.dataset.alt;
        views.forEach(view => view.setAttribute('aria-pressed', String(view === button)));
        if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
            atlasChair.animate([{ opacity: .48, transform: 'scale(1.025)' }, { opacity: 1, transform: 'scale(1)' }], { duration: 240 });
        }
    };
    views.forEach(button => button.addEventListener('click', () => selectView(button)));
}

const productionHero = $('.production-hero');
if (productionHero) {
    const slides = $$('.production-slide', productionHero);
    const dots = $$('.production-dot', productionHero);
    const controls = $('.production-controls', productionHero);
    const toggle = $('.production-toggle', controls);
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    let current = 0;
    let playing = !motion.matches;
    let timer;

    function showSlide(index) {
        current = index;
        slides.forEach((slide, position) => {
            const active = position === current;
            slide.classList.toggle('is-current', active);
            slide.setAttribute('aria-hidden', String(!active));
            dots[position].setAttribute('aria-pressed', String(active));
        });
    }

    function updatePlayback() {
        clearInterval(timer);
        const paused = !playing || document.hidden;
        productionHero.classList.toggle('is-paused', paused);
        toggle.setAttribute('aria-label', playing ? 'Metti in pausa il carosello' : 'Avvia il carosello');
        toggle.title = playing ? 'Pausa' : 'Riproduci';
        toggle.firstElementChild.textContent = playing ? 'Ⅱ' : '▶';
        if (!paused) {
            timer = setInterval(() => showSlide((current + 1) % slides.length), 8500);
        }
    }

    dots.forEach(dot => dot.addEventListener('click', () => {
        playing = false;
        showSlide(Number(dot.dataset.slide));
        updatePlayback();
    }));
    toggle.addEventListener('click', () => {
        playing = !playing;
        updatePlayback();
    });
    motion.addEventListener('change', event => {
        if (event.matches) {
            playing = false;
            updatePlayback();
        }
    });
    document.addEventListener('visibilitychange', updatePlayback);
    productionHero.classList.add('is-enhanced');
    controls.hidden = false;
    updatePlayback();
}
