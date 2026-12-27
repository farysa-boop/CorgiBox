const today = new Date();
const month = today.getMonth() + 1;   // месяцы в JS считаются с нуля
const isHoliday = month === 12 || (month === 1 && today.getDate() <= 14);

if (isHoliday) {
    const snow = document.createElement('div');
    snow.className = 'snow';

    for (let i = 0; i < 50; i++) {        // сколько снежинок
        const flake = document.createElement('span');
        const size = 2 + Math.random() * 4;

        flake.style.width = size + 'px';
        flake.style.height = size + 'px';
        flake.style.left = Math.random() * 100 + '%';
        flake.style.opacity = 0.3 + Math.random() * 0.5;
        flake.style.animationDuration = 8 + Math.random() * 10 + 's';
        flake.style.animationDelay = -Math.random() * 18 + 's';

        snow.appendChild(flake);
    }

    document.body.appendChild(snow);
}