const assignmentInput = document.getElementById("assignment-input")
const generateBtn = document.getElementById("generate-btn")
const planContainer = document.getElementById("plan-container")
let currentPlan = null
const saveBtn = document.getElementById("save-btn")
const savedPlansContainer = document.getElementById("saved-plans-container")

const handleGenerate = async () => {
    const text = assignmentInput.value.trim()

    if (!text) {
        alert("please, enter your assigment")
        return
    }

    generateBtn.disabled = true
    saveBtn.disabled = true
    generateBtn.textContent = "generating plan..."

    try {
        const response = await fetch("/api/generate_plan/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ task: text })
        })

        const data = await response.json()

        if (!response.ok) {
            throw new Error(data.error || 'failed to generate plan')
        }

        currentPlan = data.response
        const plan = renderEntry(currentPlan)
        planContainer.replaceChildren(plan)
    }
    catch (error) {
        console.log(error)
        alert(error.message)
    }
    finally {
        generateBtn.disabled = false
        generateBtn.textContent = 'Generate plan'
        saveBtn.disabled = !currentPlan
    }
}

const handleSave = async () => {
    if (!currentPlan) {
        alert("response data is empty")
        return
    }

    saveBtn.disabled = true
    saveBtn.textContent = "saving plan..."
    generateBtn.disabled = true

    try {
        const response = await fetch("/api/save_entries/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify([currentPlan])
        })

        const data = await response.json()

        if (!response.ok) {
            throw new Error(data.error || "failed to save plan")
        }

        alert('plan save successfully')
        await loadSavePlans()
    }
    catch (error) {
        console.log(error)
        alert(error.message)
    }
    finally {
        saveBtn.disabled = false
        saveBtn.textContent = "Save plan"
        generateBtn.disabled = false
    }
}

const loadSavePlans = async () => {
    try {
        const response = await fetch("/api/entries/")

        const data = await response.json()

        if (!response.ok) {
            throw new Error(data.error || 'failed to download plans')
        }

        savedPlansContainer.replaceChildren()

        for (const plan of data) {
            const button = document.createElement('button')
            button.textContent = plan.title

            button.addEventListener('click', () => {
                currentPlan = plan
                const element = renderEntry(currentPlan)
                planContainer.replaceChildren(element)
                saveBtn.disabled = false
            })

            savedPlansContainer.appendChild(button)
        }
    }
    catch (error) {
        console.log(error)
        alert(error.message)
    }
}

const renderEntry = (entry) => {
    const container = document.createElement('div')
    container.className = 'entry'
    const input = document.createElement('input')
    input.className = 'entry-input'
    input.type = 'text'
    const checkbox = document.createElement('input')
    checkbox.type = 'checkbox'
    const row = document.createElement('div')
    row.className = 'entry-row'

    input.value = entry.title
    row.appendChild(checkbox)
    row.appendChild(input)
    container.appendChild(row)

    checkbox.checked = entry.completed
    input.classList.toggle('completed', checkbox.checked)

    input.addEventListener('input', () => {
        entry.title = input.value
        console.log(input.value)
    })

    checkbox.addEventListener('change', () => {
        entry.completed = checkbox.checked
        input.classList.toggle('completed', checkbox.checked)
    })

    for (const child of entry.entries) {
        const element = renderEntry(child)
        container.appendChild(element)
    }

    return container

}


generateBtn.addEventListener('click', handleGenerate)
saveBtn.addEventListener('click', handleSave)
loadSavePlans()
