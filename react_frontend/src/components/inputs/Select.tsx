import React from 'react'



interface Props {
    id: string,
    label?: string,
    value: string,
    onChange: React.ChangeEventHandler,
    required?: boolean,
    disabled?: boolean,
    options: string[],
    defaultOption?: string,
    style?: object
}

export default function Select(props: Props) {

    const { required, disabled, defaultOption, label, style } = {
        required: false,
        disabled: false,
        label: "",
        defaultOption: "-- Choose --",
        style: {},
        ...props
    }

    return (
        <div style={{ display: "inline-block" }}>
            {label &&
                <>
                    <label htmlFor={props.id}>{required ? <strong>{props.label}*</strong> : props.label}</label>
                    <br />
                </>
            }
            <select
                id={props.id}
                name={props.id}
                value={props.value}
                onChange={props.onChange}
                required={required}
                disabled={disabled}
                style={style}
            >
                <option value="">{defaultOption}</option>
                {props.options.map(option => <option value={option} key={option}>{option}</option>)}
            </select>
        </div>
    )
}
