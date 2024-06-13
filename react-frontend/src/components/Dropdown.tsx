import { useState } from "react";

interface props {
    displayName: string;
    options: string[]
}

const Dropdown: React.FC<props> = ({ displayName, options }) => {

    const [selectionValue, setSelectionValue] = useState<string>("");

    const handleChange = (event: React.ChangeEvent<HTMLSelectElement>) => {
        setSelectionValue(event.currentTarget.value);
    }

    return (
        <div className="">
        <label>{displayName}</label><br />
        <select value={selectionValue} onChange={handleChange} id={displayName}>
            <option value=""></option>
            {options.map( (option, index ) => {
                return <option value={option} key={index}>{option}</option>
            })}
        </select><br />
        </div>
    )
}

export default Dropdown;