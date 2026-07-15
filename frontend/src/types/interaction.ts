export interface InteractionFormData {
  hcp_id: number | null;

  interaction_type: string;

  date: string;

  time: string;

  attendees: string;

  topics_discussed: string;

  materials_shared: string;

  samples_distributed: string;

  sentiment: string;

  outcomes: string;

  follow_up_actions: string;

  follow_up_date: string;

  follow_up_time: string;
}