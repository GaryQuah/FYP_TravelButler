import { apiFetch } from "./apiFetch";

// Model for human
interface Human {
  id: string;
  name: string;
  age: number;
  tripId: string;
}

// Returns a human based on humanid
export async function getHuman(humanId: string): Promise<Human> {
  const response = await apiFetch(`/api/human/${humanId}`);
  if (!response.ok) {
    throw new Error("Failed to fetch human");
  }
  const human = await response.json();
  return human;
}