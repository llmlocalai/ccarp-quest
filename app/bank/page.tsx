import BankClient from '@/components/BankClient';
import { allQuestions } from '@/lib/content';
export const metadata = { title: 'Question Bank · CCAR-P Quest' };
export default function Page() { return <BankClient items={allQuestions()} />; }
