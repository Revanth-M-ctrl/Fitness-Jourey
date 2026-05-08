document.addEventListener("DOMContentLoaded", function () {

    // ===== PARTICLES =====
    const particleContainer = document.querySelector(".particles");
    if (particleContainer) {
        for (let i = 0; i < 30; i++) {
            const p = document.createElement("div");
            p.className = "particle";
            p.style.left = Math.random() * 100 + "%";
            p.style.animationDuration = (Math.random() * 15 + 10) + "s";
            p.style.animationDelay = (Math.random() * 10) + "s";
            p.style.width = p.style.height = (Math.random() * 4 + 2) + "px";
            const colors = ["#00ff88", "#00d4ff", "#ff3366", "#a855f7"];
            p.style.background = colors[Math.floor(Math.random() * colors.length)];
            particleContainer.appendChild(p);
        }
    }

    // ===== SCROLL ANIMATIONS =====
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add("animate-in");
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1 });

    document.querySelectorAll(".stat-card, .video-card, .recipe-card, .split-card, .quick-card, .form-card").forEach(el => {
        observer.observe(el);
    });

    // ===== COUNTER ANIMATION =====
    document.querySelectorAll(".stat-value").forEach(el => {
        const target = parseInt(el.textContent) || 0;
        if (target === 0) return;
        let current = 0;
        const step = Math.ceil(target / 40);
        const suffix = el.textContent.replace(/[0-9]/g, "").trim();
        const timer = setInterval(() => {
            current += step;
            if (current >= target) {
                current = target;
                clearInterval(timer);
            }
            el.textContent = current + suffix;
        }, 30);
    });

    // ===== FILTER BUTTONS =====
    document.querySelectorAll(".filter-chip").forEach(btn => {
        btn.addEventListener("click", function () {
            document.querySelectorAll(".filter-chip").forEach(b => b.classList.remove("active"));
            this.classList.add("active");
            const filter = this.dataset.filter;

            document.querySelectorAll("[data-category]").forEach(card => {
                if (filter === "all" || card.dataset.category === filter) {
                    card.style.display = "";
                    card.style.animation = "fadeInUp 0.5s ease forwards";
                } else {
                    card.style.display = "none";
                }
            });
        });
    });

    // ===== AUTO HIDE ALERTS =====
    document.querySelectorAll(".alert").forEach(alert => {
        setTimeout(() => {
            alert.style.transition = "all 0.5s ease";
            alert.style.opacity = "0";
            alert.style.transform = "translateY(-20px)";
            setTimeout(() => alert.remove(), 500);
        }, 4000);
    });

    // ===== TYPING EFFECT =====
    const typingEl = document.querySelector(".typing-text");
    if (typingEl) {
        const text = typingEl.dataset.text || typingEl.textContent;
        typingEl.textContent = "";
        let i = 0;
        function typeChar() {
            if (i < text.length) {
                typingEl.textContent += text.charAt(i);
                i++;
                setTimeout(typeChar, 60);
            }
        }
        typeChar();
    }

    // ===== PROGRESS BAR ANIMATION =====
    document.querySelectorAll(".progress-fill").forEach(bar => {
        const target = bar.dataset.width || "0%";
        setTimeout(() => {
            bar.style.width = target;
        }, 500);
    });

    // ===== EXERCISE TIMER =====
    const timerFab = document.getElementById("timerFab");
    const timerModal = document.getElementById("timerModal");
    const timerDisplay = document.getElementById("timerDisplay");
    const startBtn = document.getElementById("timerStart");
    const resetBtn = document.getElementById("timerReset");

    let timerSeconds = 0;
    let timerInterval = null;
    let timerRunning = false;

    if (timerFab) {
        timerFab.addEventListener("click", () => {
            timerModal.classList.toggle("show");
        });
    }

    if (startBtn) {
        startBtn.addEventListener("click", () => {
            if (timerRunning) {
                clearInterval(timerInterval);
                startBtn.textContent = "▶ Start";
                timerRunning = false;
            } else {
                timerInterval = setInterval(() => {
                    timerSeconds++;
                    const m = Math.floor(timerSeconds / 60).toString().padStart(2, "0");
                    const s = (timerSeconds % 60).toString().padStart(2, "0");
                    if (timerDisplay) timerDisplay.textContent = m + ":" + s;
                }, 1000);
                startBtn.textContent = "⏸ Pause";
                timerRunning = true;
            }
        });
    }

    if (resetBtn) {
        resetBtn.addEventListener("click", () => {
            clearInterval(timerInterval);
            timerSeconds = 0;
            if (timerDisplay) timerDisplay.textContent = "00:00";
            if (startBtn) startBtn.textContent = "▶ Start";
            timerRunning = false;
        });
    }

    // ===== CHART (Report Page) =====
    const chartCanvas = document.getElementById("reportChart");
    if (chartCanvas && typeof Chart !== "undefined" && typeof reportData !== "undefined") {
        const labels = reportData.map(r => r.day ? r.day.substring(0, 3) : r.date);
        const consumed = reportData.map(r => r.consumed);
        const burnt = reportData.map(r => r.burnt);
        const protein = reportData.map(r => r.protein);

        new Chart(chartCanvas, {
            type: "bar",
            data: {
                labels: labels,
                datasets: [
                    {
                        label: "Calories Consumed",
                        data: consumed,
                        backgroundColor: "rgba(0, 255, 136, 0.5)",
                        borderColor: "#00ff88",
                        borderWidth: 2,
                        borderRadius: 8
                    },
                    {
                        label: "Calories Burnt",
                        data: burnt,
                        backgroundColor: "rgba(255, 51, 102, 0.5)",
                        borderColor: "#ff3366",
                        borderWidth: 2,
                        borderRadius: 8
                    },
                    {
                        label: "Protein (g)",
                        data: protein,
                        type: "line",
                        borderColor: "#00d4ff",
                        backgroundColor: "rgba(0, 212, 255, 0.1)",
                        borderWidth: 3,
                        pointBackgroundColor: "#00d4ff",
                        pointRadius: 5,
                        fill: true,
                        tension: 0.4,
                        yAxisID: "y1"
                    }
                ]
            },
            options: {
                responsive: true,
                interaction: { intersect: false, mode: "index" },
                plugins: {
                    legend: {
                        position: "top",
                        labels: { color: "#fff", font: { size: 13, weight: "600" }, padding: 20, usePointStyle: true }
                    },
                    title: {
                        display: true,
                        text: "📊 7-Day Fitness Overview",
                        color: "#fff",
                        font: { size: 18, weight: "800" },
                        padding: 20
                    }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: { color: "#64748b", font: { size: 12 } },
                        grid: { color: "rgba(255,255,255,0.04)" }
                    },
                    y1: {
                        position: "right",
                        beginAtZero: true,
                        ticks: { color: "#00d4ff", font: { size: 12 } },
                        grid: { display: false }
                    },
                    x: {
                        ticks: { color: "#64748b", font: { size: 12, weight: "600" } },
                        grid: { color: "rgba(255,255,255,0.04)" }
                    }
                }
            }
        });
    }

    // ===== DASHBOARD MINI CHART =====
    const miniCanvas = document.getElementById("weekChart");
    if (miniCanvas && typeof Chart !== "undefined" && typeof weekData !== "undefined") {
        const wd = JSON.parse(weekData);
        new Chart(miniCanvas, {
            type: "line",
            data: {
                labels: wd.map(d => d.date),
                datasets: [
                    {
                        label: "Consumed",
                        data: wd.map(d => d.consumed),
                        borderColor: "#00ff88",
                        backgroundColor: "rgba(0,255,136,0.1)",
                        fill: true,
                        tension: 0.4,
                        borderWidth: 3,
                        pointRadius: 4,
                        pointBackgroundColor: "#00ff88"
                    },
                    {
                        label: "Burnt",
                        data: wd.map(d => d.burnt),
                        borderColor: "#ff3366",
                        backgroundColor: "rgba(255,51,102,0.1)",
                        fill: true,
                        tension: 0.4,
                        borderWidth: 3,
                        pointRadius: 4,
                        pointBackgroundColor: "#ff3366"
                    }
                ]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { labels: { color: "#fff", font: { size: 12 }, usePointStyle: true } }
                },
                scales: {
                    y: { beginAtZero: true, ticks: { color: "#64748b" }, grid: { color: "rgba(255,255,255,0.04)" } },
                    x: { ticks: { color: "#64748b" }, grid: { color: "rgba(255,255,255,0.04)" } }
                }
            }
        });
    }

});