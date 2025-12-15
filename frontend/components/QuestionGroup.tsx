import ScaleQuestion from "./ScaleQuestion";

type Question = {
  id: string;
  text: string;
  subdomain: string;
};

type Props = {
  subdomain: string;
  questions: Question[];
  answers: Record<string, number>;
  onChange: (id: string, value: number) => void;
};

export default function QuestionGroup({
  subdomain,
  questions,
  answers,
  onChange,
}: Props) {
  return (
    <div className="mb-10">
      <h2 className="text-xl font-semibold mb-4">{subdomain}</h2>
      {questions.map(q => (
        <ScaleQuestion
          key={q.id}
          id={q.id}
          text={q.text}
          value={answers[q.id]}
          onChange={onChange}
        />
      ))}
    </div>
  );
}
