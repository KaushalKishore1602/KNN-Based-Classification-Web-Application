const canvas = document.getElementById("particle-canvas");
const ctx = canvas.getContext("2d");

let particles = [];
const count = 90;

function resize() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
}
resize();

window.onresize = resize;

class Particle {
    constructor() {
        this.x = Math.random() * canvas.width;
        this.y = Math.random() * canvas.height;
        this.vx = (Math.random() - .5) * 0.7;
        this.vy = (Math.random() - .5) * 0.7;
        this.size = Math.random() * 3 + 1;
    }
    draw() {
        ctx.fillStyle = "#00eaff";
        ctx.shadowBlur = 12;
        ctx.shadowColor = "#00eaff";
        ctx.beginPath();
        ctx.arc(this.x,this.y,this.size,0,Math.PI*2);
        ctx.fill();
    }
    update() {
        this.x += this.vx;
        this.y += this.vy;
        if(this.x<0||this.x>canvas.width) this.vx*=-1;
        if(this.y<0||this.y>canvas.height) this.vy*=-1;
        this.draw();
    }
}

function init() {
    for(let i=0;i<count;i++) particles.push(new Particle());
}
init();

function animate() {
    ctx.clearRect(0,0,canvas.width,canvas.height);
    particles.forEach(p=>p.update());
    requestAnimationFrame(animate);
}
animate();
