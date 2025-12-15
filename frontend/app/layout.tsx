import "./globals.css";

export const metadata = {
  title: "Career Psychometric Assessment",
  description: "Student career profiling questionnaire",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className="bg-gray-100 text-gray-900">
        {children}
      </body>
    </html>
  );
}
