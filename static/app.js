let mediaRecorder;
let chunks = [];
let recording = false;

const button =
    document.getElementById("record");

const statusText =
    document.getElementById("status");

async function loadSession(){

    const response =
        await fetch("/session");

    const session =
        await response.json();

    renderSession(
        session,
        {}
    );
}

function renderSession(
    session,
    changed
){

    const div =
        document.getElementById(
            "session"
        );

    div.innerHTML = "";

    Object.entries(session)
        .forEach(
            ([key,val])=>{

                const item =
                    document.createElement(
                        "div"
                    );

                item.className =
                    "state-item";

                if(changed[key]){

                    item.classList.add(
                        "changed"
                    );
                }

                item.innerHTML = `
                    <strong>${key}</strong><br>
                    ${
                        val
                        ? "✅ " + val
                        : '<span class="empty">❌ kosong</span>'
                    }
                `;

                div.appendChild(
                    item
                );
            }
        );
}

function addMessage(
    role,
    text
){

    const div =
        document.createElement(
            "div"
        );

    div.className =
        `message ${role}`;

    div.innerHTML = `
        <b>
        ${
            role === "user"
            ? "User"
            : "Agent"
        }
        </b>
        <br><br>
        ${text}
    `;

    document
        .getElementById(
            "conversation"
        )
        .prepend(div);
}

button.onclick = async ()=>{

    if(!recording){

        const stream =
            await navigator
            .mediaDevices
            .getUserMedia({
                audio:true
            });

        mediaRecorder =
            new MediaRecorder(
                stream
            );

        chunks = [];

        mediaRecorder.ondataavailable =
            event => {

                chunks.push(
                    event.data
                );

            };

        mediaRecorder.onstop =
            async ()=>{

                statusText.innerText =
                    "⏳ Memproses...";

                const blob =
                    new Blob(
                        chunks,
                        {
                            type:"audio/webm"
                        }
                    );

                const form =
                    new FormData();

                form.append(
                    "audio",
                    blob,
                    "audio.webm"
                );

                try{

                    const response =
                        await fetch(
                            "/voice",
                            {
                                method:"POST",
                                body:form
                            }
                        );

                    const data =
                        await response.json();

                    addMessage(
                        "user",
                        data.user_text
                    );

                    addMessage(
                        "agent",
                        data.response
                    );

                    const changed =
                        {};

                    Object.entries(
                        data.extracted
                    ).forEach(
                        ([key,val])=>{

                            if(
                                val !== null &&
                                val !== ""
                            ){
                                changed[key] = true;
                            }

                        }
                    );

                    renderSession(
                        data.session,
                        changed
                    );

                    const audio =
                        new Audio(
                            data.audio +
                            "?t=" +
                            Date.now()
                        );

                    audio.play();

                    statusText.innerText =
                        "✅ Selesai";

                }
                catch(err){

                    console.error(
                        err
                    );

                    statusText.innerText =
                        "❌ Error";
                }
            };

        mediaRecorder.start();

        recording = true;

        button.classList.add(
            "recording"
        );

        statusText.innerText =
            "🔴 Sedang merekam...";

    }
    else{

        mediaRecorder.stop();

        recording = false;

        button.classList.remove(
            "recording"
        );

        statusText.innerText =
            "📤 Mengirim audio...";
    }
};

document
.getElementById(
    "resetBtn"
)
.onclick =
async ()=>{

    await fetch(
        "/reset",
        {
            method:"POST"
        }
    );

    document
        .getElementById(
            "conversation"
        )
        .innerHTML = "";

    loadSession();

    statusText.innerText =
        "Session direset";
};

loadSession();