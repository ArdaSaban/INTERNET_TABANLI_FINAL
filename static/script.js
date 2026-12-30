
document.addEventListener("DOMContentLoaded", function () {

    // Otomobilleri listeleme ve arama işlemleri
    const carList = document.getElementById("carList");

    if (carList) {
        const searchInput = document.getElementById("searchInput");
        const clearSearch = document.getElementById("clearSearch");
        const resultCount = document.getElementById("resultCount");
        const emptyMessage = document.getElementById("emptyMessage");

        let otomobiller = [];

        function otomobilleriGoster(liste) {
            carList.innerHTML = "";

            liste.forEach(function (otomobil) {
                const kart = document.createElement("div");
                kart.className = "car-card";

                kart.innerHTML = `
                    <div class="car-card-content">
                        <span class="car-brand">${otomobil.marka}</span>
                        <h3>${otomobil.model}</h3>
                        <p>${otomobil.aciklama}</p>
                        <div class="car-details">
                            <span>Motor: ${otomobil.motor || "Belirtilmedi"}</span>
                            <span>Yıl: ${otomobil.yil || "Belirtilmedi"}</span>
                        </div>
                    </div>
                `;

                carList.appendChild(kart);
            });

            resultCount.textContent = "Toplam " + liste.length + " otomobil bulundu.";
            emptyMessage.hidden = liste.length !== 0;
        }

        fetch("/api/otomobiller")
            .then(response => {
                if (!response.ok) {
                    throw new Error("Otomobiller alınamadı.");
                }
                return response.json();
            })
            .then(data => {
                otomobiller = data;
                otomobilleriGoster(otomobiller);
            })
            .catch(error => {
                resultCount.textContent = "Otomobiller yüklenirken hata oluştu.";
                console.error(error);
            });

        searchInput.addEventListener("input", function () {
            const aranan = searchInput.value.trim().toLocaleLowerCase("tr-TR");

            const filtrelenen = otomobiller.filter(function (otomobil) {
                const baslik = (otomobil.marka + " " + otomobil.model)
                    .toLocaleLowerCase("tr-TR");

                return baslik.includes(aranan);
            });

            otomobilleriGoster(filtrelenen);
        });

        clearSearch.addEventListener("click", function () {
            searchInput.value = "";
            otomobilleriGoster(otomobiller);
        });
    }

    // Yeni otomobil ekleme işlemi
    const carForm = document.getElementById("carForm");

    if (carForm) {
        carForm.addEventListener("submit", function (event) {
            event.preventDefault();

            const otomobil = {
                marka: document.getElementById("marka").value,
                model: document.getElementById("model").value,
                aciklama: document.getElementById("aciklama").value,
                motor: document.getElementById("motor").value,
                yil: document.getElementById("yil").value
            };

            fetch("/api/otomobiller", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(otomobil)
            })
                .then(response => response.json().then(data => ({
                    status: response.status,
                    data: data
                })))
                .then(result => {
                    const formMessage = document.getElementById("formMessage");

                    if (result.status === 201) {
                        formMessage.textContent = result.data.mesaj;
                        formMessage.className = "form-message success";
                        carForm.reset();
                    } else {
                        formMessage.textContent = result.data.hata;
                        formMessage.className = "form-message error";
                    }
                })
                .catch(error => {
                    console.error(error);
                    document.getElementById("formMessage").textContent =
                        "Bir hata oluştu. Lütfen tekrar deneyin.";
                });
        });
    }

});
