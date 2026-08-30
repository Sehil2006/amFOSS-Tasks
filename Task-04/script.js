const api_connect = "https://api.coingecko.com/api/v3";
const endpoint = `${api_connect}/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=25&page=1&sparkline=false`;
const coinimg = document.getElementById('chartCoinIcon');
const maincardtxt = document.getElementById('chartTitle');
const ChartPrice = document.getElementById('chartPrice');
const cards = document.querySelectorAll('.card');
const timeButtons = document.querySelectorAll('.timebtn');
const search = document.getElementById('search-place');
const toggle = document.getElementById('Toggle');
let chartInstance = null;
let currentCoinId = 'bitcoin';
let currentDays = '1';
async function fetchCoin() {
    let data;
    try {
        const response = await fetch(endpoint);
        data = await response.json();
        console.log(data);
    }
    catch (error) {
        console.error("Failed to connect", error);
    }
    const CoinBtc = data[0];
    const Coinimg = CoinBtc.image;
    const CoinName = CoinBtc.name;
    const CurrentPrice = CoinBtc.current_price;
    coinimg.src = Coinimg;
    maincardtxt.textContent = CoinName;
    ChartPrice.textContent = "$" + CurrentPrice.toLocaleString();

    cards.forEach((card, index) => {
        const img = card.querySelector('.cardheader img');
        const CardCurrencyName = card.querySelector('.cardheader h1');
        const CardSymbolName = card.querySelector('.cardheader h2');
        const CardPrice = card.querySelector('.price h1');
        const CardUpdown = card.querySelector('.price .updown h1');
        const CardCoin = data[index];
        const change24h = CardCoin.price_change_percentage_24h;
        const isNegtive = change24h < 0;
        const arrow = isNegtive ? '▼' : '▲';
        const perc = Math.abs(change24h).toFixed(2) + '%';
        const styleupdown = card.querySelector('.updown');
        img.src = CardCoin.image;
        CardSymbolName.textContent = CardCoin.symbol;
        CardPrice.textContent = '$' + CardCoin.current_price.toLocaleString();
        CardCurrencyName.textContent = CardCoin.name;
        CardUpdown.textContent = `${arrow}${perc}`
        // const updownbg = isNegtive ? '#2f2633' : '#193239';
        // const updowncolor = isNegtive ? '#ef4444' : '#0fb880';
        if (isNegtive) {
            styleupdown.classList.remove('green');
            styleupdown.classList.add('red');
        } else {
            styleupdown.classList.remove('red');
            styleupdown.classList.add('green');
        }
        card.addEventListener('click', () => {
            currentCoinId = CardCoin.id;
            coinimg.src = CardCoin.image;
            maincardtxt.textContent = CardCoin.name;
            ChartPrice.textContent = '$' + CardCoin.current_price.toLocaleString();
            ImportChart(currentCoinId, currentDays);
            window.scrollTo({
                top: 0,
                behavior: 'smooth'
            });
        });
    });
}
async function ImportChart(id, days) {
    let data1;
    try {
        const response1 = await fetch(`${api_connect}/coins/${id}/market_chart?vs_currency=usd&days=${days}`);
        data1 = await response1.json();
        console.log(data1);
        const price = data1.prices;
        const label = price.map(item => {
            const date = new Date(item[0]);
            return days === '1'
                ? date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : date.toLocaleDateString();
        });

        if (chartInstance) {
            chartInstance.destroy();
        }
        const timeprice = price.map(item => item[1]);
        console.log(label);
        console.log(timeprice);
        const Graph = document.getElementById('cryptoChart').getContext('2d');
        const startprice = timeprice[0];
        const current_price = timeprice[timeprice.length - 1];
        const Graphcolor = current_price > startprice ? '#22c55e' : '#ef4444';

        chartInstance = new Chart(Graph, {
            type: 'line',
            data: {
                labels: label,
                datasets: [{
                    label: `${id.toUpperCase()} Price (USD)`,
                    data: timeprice,
                    borderColor: Graphcolor,
                    borderWidth: 2,
                    fill: false,
                    tension: 0.1,
                    pointRadius: 0
                }]
            },

            options: {
                plugins: {
                    legend: {
                        display: false // 👈 Hides the legend box
                    }
                },
                scales: {
                    x: {
                        grid: {
                            display: false // Hides vertical grid lines
                        },
                        ticks: {
                            color: '#989595' // 👈 X-axis labels color (e.g., white or '#9ca3af' for gray)
                        }
                    },
                    y: {
                        ticks: {
                            color: '#989595'
                        }
                    }
                }
            }
        });
    }
    catch (error) {
        console.error("Failed to connect", error);
    }
}
timeButtons.forEach(button => {
    button.addEventListener('click', (e) => {
        currentDays = e.currentTarget.dataset.days;
        timeButtons.forEach(btn => btn.classList.remove('active'));
        e.currentTarget.classList.add('active');
        ImportChart(currentCoinId, currentDays);
    });
});
search.addEventListener('input', (e) => {
    const searchxt = e.target.value.trim().toLowerCase();
    cards.forEach(card => {
        const searchname = card.querySelector('.cardheader h1');
        const searchsymbol = card.querySelector('.cardheader h2');

        const name = searchname ? searchname.textContent.toLowerCase() : '';
        const symbol = searchsymbol ? searchsymbol.textContent.toLowerCase() : '';
        const matches = searchxt === '' || name.includes(searchxt) || symbol.includes(searchxt);
        card.style.display = matches ? '' : 'none';
    });
});
toggle.addEventListener('click', () => {
    const isLight = document.body.style.backgroundColor === '#e4e7ec' ||
        document.body.style.backgroundColor === 'rgb(228, 231, 236)';
    const logotxt = document.querySelector('.brand-logo');
    const searchlogo = document.querySelector('.searchicon');
    const main = document.querySelector('.main');
    if (isLight) {
        document.body.style.backgroundColor = '#0d0d0f';
        document.body.style.color = '#ffffff';
        logotxt.style.color = "#ffffff";
        main.style.backgroundColor = '#4d4d4d98';
        main.style.boxShadow = '0 0 0';
        searchlogo.style.filter = "invert(0)";
        toggle.style.backgroundColor = '#0d0d0f'
        cards.forEach(card => {
            card.style.backgroundColor = 'rgba(46, 46, 46, 0.742)';
            card.querySelector('.txtprice h1').style.color = 'rgb(203, 203, 203)';
            card.querySelector('.price h1').style.color = '#ffffff';
        });
        document.querySelector('.timebuttons').style.backgroundColor = '#18181c'
        document.querySelector('.wishlist').style.backgroundColor = 'rgba(57, 57, 57, 0.589)';
        document.getElementById('themetoggle').src = 'Image/dark.svg'


    } else {
        document.body.style.backgroundColor = 'rgb(228, 231, 236)';
        document.body.style.color = '#000000';
        logotxt.style.color = '#0d0d0f';
        searchlogo.style.filter = "invert(1)"
        main.style.backgroundColor = '#ffffff'
        main.style.boxShadow = '0 0 50px 10px #0000004e'
        toggle.style.backgroundColor = '#f8fafc'
        cards.forEach(card => {
            card.style.backgroundColor = '#ffffff';
            card.querySelector('.txtprice h1').style.color = '#242424d8';
            card.querySelector('.price h1').style.color = '#000000';
        });
        document.querySelector('.timebuttons').style.backgroundColor = '#6dafdba2';
        document.querySelector('.wishlist').style.backgroundColor = '#6dafdba2';
        document.getElementById('themetoggle').src = 'Image/sun.svg'
        document.getElementById('themetoggle').style.width = "2rem"

    }
});
fetchCoin();
ImportChart(currentCoinId, currentDays);

