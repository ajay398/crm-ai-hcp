import type { InteractionFormData } from "../types/interaction";

export const defaultInteractionValues: InteractionFormData = {
  hcp_id: null,

  interaction_type: "Meeting",

  date: "",

  time: "",

  attendees: "",

  topics_discussed: "",

  materials_shared: "",

  samples_distributed: "",

  sentiment: "Neutral",

  outcomes: "",

  follow_up_actions: "",

  follow_up_date: "",

  follow_up_time: "",
};