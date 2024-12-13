import React from 'react'



interface Props {
    id: string,
    label: string,
    value: string,
    onChange: React.ChangeEventHandler,
    list: string[],
    required?: boolean,
    autoComplete?: string,
    disabled?: boolean
}

export default function Search(props: Props) {

    // required and autoComplete aren't required props, and their default values
    // below are replaced if passed in
    const { required, autoComplete, disabled } = {
        required: false,
        autoComplete: "on",
        disabled: false,
        ...props
    }


    
    return (
        <div className="form--search" style={{ display: "inline-block" }}>
            <label htmlFor={props.id}>{required ? <strong>{props.label}*</strong> : props.label}</label>
            <br />
            <input
                type="search"
                required={required}
                name={props.id}
                value={props.value}
                onChange={props.onChange}
                autoComplete={autoComplete}
                id={props.id}
                className="text-input"
                list={props.id + "datalist"}
                disabled={disabled}
            />
            <datalist id={props.id + "datalist"}>
                {props.list.map(data => <option value={data} key={data} />)}
            </datalist>
        </div>
    )
}
