const form = document.getElementById("task-form");
const tasksList = document.getElementById("tasks-list");

async function fetchTasks() {
    const res = await fetch("/tasks");
    const tasks = await res.json();
    renderTasks(tasks);
}

function renderTasks(tasks) {
    tasksList.innerHTML = "";
    tasks.forEach(task => {
        const li = document.createElement("li");
        li.className = task.done ? "done" : "";
        li.innerHTML = `
            <span>${task.title} (Prazo: ${task.due_date})</span>
            <div class="actions">
                <button onclick="toggleDone(${task.id}, ${task.done})">${task.done ? "Desmarcar" : "Concluir"}</button>
                <button onclick="deleteTask(${task.id})">Excluir</button>
            </div>
        `;
        tasksList.appendChild(li);
    });
}

async function toggleDone(id, done) {
    await fetch(`/tasks/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ done: !done }),
    });
    fetchTasks();
}

async function deleteTask(id) {
    if(confirm("Deseja realmente excluir essa tarefa?")) {
        await fetch(`/tasks/${id}`, { method: "DELETE" });
        fetchTasks();
    }
}

form.addEventListener("submit", async e => {
    e.preventDefault();
    const title = form.title.value.trim();
    const due_date = form.due_date.value;
    if(!title || !due_date) return alert("Preencha todos os campos");
    
    await fetch("/tasks", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title, due_date }),
    });
    form.reset();
    fetchTasks();
});

// Inicializa a lista
fetchTasks();
