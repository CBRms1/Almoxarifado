import { useState } from "react"
import { createMaterial } from "../../api/materialService"

const MaterialForm = () => {
    const [description, setDescription] = useState('')
    const [unit, setUnit] = useState('UN')

    const handleDescription = event => {
        return setDescription(event.target.value)
    }

    const handleUnit = event => {
        return setUnit(event.target.value)
    }

    const handleSubmit = async event => {
        event.preventDefault()

        createMaterial({
            "description": description,
            "unit": unit
        })
    }

    return (
        <form onSubmit={handleSubmit}>
            <div>
                <label htmlFor="description">descrição: </label>
                <textarea
                    name="description"
                    id="description"
                    placeholder="descrição do material ..."
                    value={description}
                    onChange={handleDescription}
                />
            </div>
            <div>
                <label htmlFor="unit">
                    unidade: 
                </label>
                <select
                    name="unit"
                    id="unit" 
                    value={unit}
                    onChange={handleUnit}
                    required
                >
                    <option value="UN">UN</option>
                    <option value="CX">CX</option>
                    <option value="PCT">PCT</option>
                    <option value="PAR">PAR</option>
                    <option value="KG">KG</option>
                    <option value="G">G</option>
                    <option value="L">L</option>
                    <option value="ML">ML</option>
                    <option value="JG">JG</option>
                    <option value="RL">RL</option>
                    <option value="SC">SC</option>
                    <option value="KIT">KIT</option>
                    <option value="M">M</option>
                    <option value="DZ">DZ</option>
                </select>
            </div>
            <div>
                <button type="submit">cadastrar material</button>
            </div>
        </form>
    )
}

export default MaterialForm