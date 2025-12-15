type Props = {
  id: string;
  text: string;
  value?: number;
  onChange: (id: string, value: number) => void;
};

export default function ScaleQuestion({ id, text, value, onChange }: Props) {
  return (
    <div className="mb-6">
      <p className="font-medium">{text}</p>
      <div className="flex gap-2 mt-2">
        {[1, 2, 3, 4, 5].map(v => (
          <button
            key={v}
            type="button"
            onClick={() => onChange(id, v)}
            className={`px-3 py-1 border rounded
              ${value === v ? "bg-blue-600 text-white" : "bg-white"}`}
          >
            {v}
          </button>
        ))}
      </div>
    </div>
  );
}
