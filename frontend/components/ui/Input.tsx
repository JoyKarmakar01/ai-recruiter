import type { InputHTMLAttributes } from "react";

type InputProps = InputHTMLAttributes<HTMLInputElement>;

export default function Input({ className, ...rest }: InputProps) {
  return (
    <input
      {...rest}
      className={
        "border rounded-lg px-3 py-2 text-sm w-full " + (className ?? "")
      }
    />
  );
}
