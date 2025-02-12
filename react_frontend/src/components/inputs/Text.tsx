import React from 'react'



interface Props {
    id: string,
    label: string,
    value: string,
    onChange: React.ChangeEventHandler,
    required?: boolean,
    autoComplete?: string,
    disabled?: boolean,
    style?: object,
    maxLength?: number|undefined
}

export default function Text(props: Props) {

    const { required, autoComplete, disabled, style, maxLength } = {
        required: false,
        autoComplete: "on",
        disabled: false,
        style: {},
        maxLength: undefined,
        ...props
    }

    return (
        <div style={{ display: "inline-block" }}>
            <label htmlFor={props.id}>{required ? <strong>{props.label}*</strong> : props.label}</label>
            <br />
            <input
                type="text"
                required={required}
                name={props.id}
                value={props.value}
                onChange={props.onChange}
                autoComplete={autoComplete}
                id={props.id}
                disabled={disabled}
                style={style}
                className="text-input"
                maxLength={maxLength}
            />
        </div>
    )
}
