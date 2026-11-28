const assignmentInput = document.getElementById("assignment-input")
const generateBtn = document.getElementById("generate-btn")
const planContainer = document.getElementById("plan-container")

const handleGenerate = async () => {
    const text = assignmentInput.value.trim()

    if (!text) {
        alert("please, enter your assigment")
        return
    }

    generateBtn.disabled = true
    generateBtn.textContent = "generating plan..."

    try {
        const response = await fetch("/api/generate_plan/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ task: text })
        })

        const data = await response.json()

        if(!response.ok) {
            throw new Error(data.error || 'failed to generate plan')
        }

        const plan = renderEntry(data.response)
        planContainer.replaceChildren(plan)

        console.log(data)
    }
    catch (error) {
        console.log(error)
        alert(error.message)
    }
    finally {
        generateBtn.disabled = false
        generateBtn.textContent = 'generate plan'
    }
}

const renderEntry = (entry) => {
    const container = document.createElement('div')
    const heading = document.createElement('h3')
    
    heading.textContent = entry.title
    container.appendChild(heading)

    for (const child of entry.entries) {
        const element = renderEntry(child)
        container.appendChild(element) 
    }

    return container

}

generateBtn.addEventListener('click', handleGenerate)
