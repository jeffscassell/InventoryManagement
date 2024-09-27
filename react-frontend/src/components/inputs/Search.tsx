import React from 'react'



interface Props {
    id: string,
    label: string,
    value: string,
    handleChange: React.ChangeEventHandler,
    list: string[],
    required?: boolean,
    autoComplete?: string
}

export default function Search(props: Props) {

    // required and autoComplete aren't required props, and their default values
    // below are replaced if passed in
    const { required, autoComplete } = {
        required: false,
        autoComplete: "on",
        ...props
    }


    
    return (
        <div className="form--search">
            <label htmlFor={props.id}>{props.label}</label>
            <br />
            <input
                type="search"
                required={required}
                name={props.id}
                value={props.value}
                onChange={props.handleChange}
                autoComplete={autoComplete}
                id={props.id}
                list={props.id + "-datalist"}
            />
            <datalist id={props.id + "-datalist"}>
                {props.list.map((data, index) => <option value={data} key={index} />)}
            </datalist>
        </div>
    )
}
