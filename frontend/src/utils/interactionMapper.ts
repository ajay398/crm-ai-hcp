import type { InteractionFormData } from "../types/interaction";

export interface CreateInteractionPayload {
  hcp_id: number;
  interaction_type: string;
  interaction_date: string;
  notes: string;
  sentiment: string | null;
  follow_up_date: string | null;
}

const interactionTypeMap: Record<string, string> = {
  Meeting: "VISIT",
  Call: "CALL",
  Email: "EMAIL",
  Chat: "CHAT",
};

const sentimentMap: Record<string, string> = {
  Positive: "POSITIVE",
  Neutral: "NEUTRAL",
  Negative: "NEGATIVE",
};

export const mapInteractionForm = (
  form: InteractionFormData
): CreateInteractionPayload => {
  return {
    hcp_id: Number(form.hcp_id),

    interaction_type:
      interactionTypeMap[form.interaction_type] ??
      form.interaction_type,

    interaction_date: `${form.date}T${form.time}:00`,

    notes: form.topics_discussed,

    sentiment: form.sentiment
      ? sentimentMap[form.sentiment]
      : null,

    follow_up_date:
      form.follow_up_date && form.follow_up_time
        ? `${form.follow_up_date}T${form.follow_up_time}:00`
        : null,
  };
};