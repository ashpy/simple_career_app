"use client";

import { useEffect, useState } from "react";
import { fetchQuestions } from "../../lib/api";
import QuestionGroup from "../../components/QuestionGroup";

type Question = {
  id: string;
  text: string;
  subdomain: string;
};

export default function Home() {
  const [questions, setQuestions] = useState<Question[]>([]);
  const [answers, setAnswers] = useState<Record<string, number>>({});

  useEffect(() => {
    fetchQuestions("interest").then(data => {
      setQuestions(data.questions);
    });
  }, []);

  const grouped = questions.reduce((acc: any, q) => {
    acc[q.subdomain] = acc[q.subdomain] || [];
    acc[q.subdomain].push(q);
    return acc;
  }, {});

  const handleChange = (id: string, value: number) => {
    setAnswers(prev => ({ ...prev, [id]: value }));
  };

  return (
    <main className="max-w-4xl mx-auto p-6">
      <h1 className="text-3xl font-bold mb-8">
        Psychometric Questionnaire
      </h1>

      {Object.entries(grouped).map(([subdomain, qs]) => (
        <QuestionGroup
          key={subdomain}
          subdomain={subdomain}
          questions={qs as Question[]}
          answers={answers}
          onChange={handleChange}
        />
      ))}
    </main>
  );
}
