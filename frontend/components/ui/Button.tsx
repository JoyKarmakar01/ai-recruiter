import type { ButtonHTMLAttributes, ReactNode } from "react";

type ButtonProps = ButtonHTMLAttributes<HTMLButtonElement> & {
  children: ReactNode;
};

export default function Button({ children, className, ...rest }: ButtonProps) {
  return (
    <button
      {...rest}
      className={
        "px-3 py-2 rounded-lg text-sm border bg-black text-white " +
        (className ?? "")
      }
    >
      {children}
    </button>
  );
}
