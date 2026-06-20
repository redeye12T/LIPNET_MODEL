const videoInput =
document.getElementById("videoInput");

const preview =
document.getElementById("preview");

const predictBtn =
document.getElementById("predictBtn");

const showVideosBtn =
document.getElementById("showVideosBtn");

const loader =
document.getElementById("loader");

const result =
document.getElementById("result");

const videoGallery =
document.getElementById("videoGallery");


// =========================
// Video Preview
// =========================

videoInput.addEventListener(
    "change",
    () => {

        const file =
        videoInput.files[0];

        if(!file) return;

        const videoURL =
        URL.createObjectURL(file);

        preview.src =
        videoURL;

        preview.style.display =
        "block";

        preview.load();

        console.log(
            "Video Selected:",
            file.name
        );
    }
);


// =========================
// Predict Button
// =========================

predictBtn.addEventListener(
    "click",
    async () => {

        const file =
        videoInput.files[0];

        if(!file){

            alert(
                "Please select a video first."
            );

            return;
        }

        const formData =
        new FormData();

        formData.append(
            "file",
            file
        );

        loader.style.display =
        "block";

        result.innerHTML =
        "Uploading Video...";

        try{

            const response =
            await fetch(
                "http://127.0.0.1:8000/predict",
                {
                    method:"POST",
                    body:formData
                }
            );

            const data =
            await response.json();

            console.log(
                "Prediction Response:",
                data
            );

            loader.style.display =
            "none";

            if(data.success){

                result.innerHTML =
                `
                <div>
                    <h3>
                        Prediction
                    </h3>

                    <p>
                        ${data.Prediction}
                    </p>
                </div>
                `;

            }
            else{

                result.innerHTML =
                `
                Prediction Failed
                `;
            }

        }
        catch(error){

            console.error(error);

            loader.style.display =
            "none";

            result.innerHTML =
            `
            Server Error
            `;
        }

    }
);


// =========================
// Show Uploaded Videos
// =========================

showVideosBtn.addEventListener(
    "click",
    async () => {

        try{

            videoGallery.innerHTML =
            `
            Loading Videos...
            `;

            const response =
            await fetch(
                "http://127.0.0.1:8000/videos"
            );

            const data =
            await response.json();

            console.log(
                "Video List:",
                data
            );

            videoGallery.innerHTML =
            "";

            if(
                !data.videos ||
                data.videos.length === 0
            ){

                videoGallery.innerHTML =
                `
                <p>
                    No videos found.
                </p>
                `;

                return;
            }

            data.videos.forEach(
                (video) => {

                    const card =
                    document.createElement(
                        "div"
                    );

                    card.className =
                    "video-card";

                    card.innerHTML =
                    `
                    <h3>
                        ${video.name}
                    </h3>

                    <video
                        controls
                        preload="metadata"
                    >
                        <source
                            src="http://127.0.0.1:8000${video.url}"
                        >
                    </video>
                    `;

                    videoGallery.appendChild(
                        card
                    );
                }
            );

        }
        catch(error){

            console.error(error);

            videoGallery.innerHTML =
            `
            Failed to load videos
            `;
        }

    }
);


// =========================
// Auto Load Videos
// =========================

window.addEventListener(
    "load",
    () => {

        showVideosBtn.click();
    }
);