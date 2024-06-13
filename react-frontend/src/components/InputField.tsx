import { useState } from "react";

interface props {
    displayName: string;
    value?: string;
}


const InputField: React.FC<props> = ({ displayName, value = "" } ) => {

    const [input, setInput] = useState<string>(value);

    const handleChange = (event: React.ChangeEvent<HTMLInputElement>) => {
        setInput(event.currentTarget.value);
    }

    return (
        <div className="">
            <label className="label" htmlFor={value}>{displayName}</label><br />
             <input value={input} onChange={handleChange} id={value}></input>
        </div>
    )
}
export default InputField;