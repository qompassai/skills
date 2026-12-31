use dioxus::prelude::*;

const STYLE: &str = include_str!("../assets/style.css");

#[derive(Clone, PartialEq, Debug)]
enum Status {
    Waiting,
    InRoom,
    Done,
    NoShow,
}

#[derive(Clone, PartialEq, Debug)]
struct Patient {
    token: u32,
    name: String,
    doctor: String,
    reason: String,
    arrived: String,
    fee: u32,
    status: Status,
}

fn seed() -> Vec<Patient> {
    let p = |token, name: &str, doctor: &str, reason: &str, arrived: &str, fee, status| Patient {
        token,
        name: name.into(),
        doctor: doctor.into(),
        reason: reason.into(),
        arrived: arrived.into(),
        fee,
        status,
    };
    vec![
        p(14, "Lakshmi Narayanan", "Dr. Rao", "Fever, 3 days", "09:12", 400, Status::Done),
        p(15, "Arjun Mehta", "Dr. Rao", "Follow-up: blood pressure", "09:25", 300, Status::Done),
        p(16, "Fatima Sheikh", "Dr. Iyer", "Vaccination (child)", "09:41", 650, Status::InRoom),
        p(17, "Rohan Das", "Dr. Rao", "Back pain", "09:58", 400, Status::Waiting),
        p(18, "Meera Krishnamurthy-Venkataraman", "Dr. Iyer", "Skin rash on both arms, itching at night", "10:03", 400, Status::Waiting),
        p(19, "Sanjay Kulkarni", "Dr. Rao", "Diabetes review", "10:10", 300, Status::Waiting),
        p(20, "Priya Pillai", "Dr. Iyer", "Ear pain", "10:16", 400, Status::NoShow),
    ]
}

/// The token of the next waiting patient (lowest token).
fn next_waiting(list: &[Patient]) -> Option<u32> {
    list.iter().filter(|p| p.status == Status::Waiting).map(|p| p.token).min()
}

fn main() {
    dioxus::launch(App);
}

#[component]
fn App() -> Element {
    let mut patients = use_signal(seed);
    let mut selected = use_signal(|| None::<u32>);

    // Pretend to sync with the clinic server every 20 seconds.
    use_future(move || async move {
        loop {
            tokio_sleep(20).await;
            println!("synced {} patients", patients.read().len());
        }
    });

    let waiting = patients.read().iter().filter(|p| p.status == Status::Waiting).count();
    let done = patients.read().iter().filter(|p| p.status == Status::Done).count();
    let collected: u32 = patients.read().iter().filter(|p| p.status == Status::Done).map(|p| p.fee).sum();

    let mut set_status = move |token: u32, status: Status| {
        if let Some(p) = patients.write().iter_mut().find(|p| p.token == token) {
            p.status = status;
        }
    };

    rsx! {
        style { {STYLE} }
        div { class: "page",
            div { class: "hero",
                div {
                    h1 { "Welcome back, Sunrise Clinic 👋" }
                    p { class: "sub", "Here's what's happening at the front desk today." }
                }
                button {
                    class: "btn btn-primary",
                    onclick: move |_| {
                        if let Some(t) = next_waiting(&patients.read()) {
                            set_status(t, Status::InRoom);
                            selected.set(Some(t));
                        }
                    },
                    "🔔 Call next patient"
                }
            }
            div { class: "stats",
                div { class: "card stat", span { class: "label", "WAITING" } span { class: "value", "{waiting}" } }
                div { class: "card stat", span { class: "label", "SEEN TODAY" } span { class: "value", "{done}" } }
                div { class: "card stat", span { class: "label", "COLLECTED" } span { class: "value", "₹{collected}" } }
            }
            div { class: "card",
                div { class: "card-head",
                    h2 { "TODAY'S QUEUE" }
                    span { class: "count", "{patients.read().len()}" }
                }
                for p in patients.read().iter().cloned() {
                    div {
                        key: "{p.token}",
                        class: if selected() == Some(p.token) { "card row selected" } else { "card row" },
                        onclick: move |_| selected.set(Some(p.token)),
                        div { class: "token", "#{p.token}" }
                        div { class: "who",
                            div { class: "name", "{p.name}" }
                            div { class: "meta", "{p.doctor} · {p.reason} · arrived {p.arrived}" }
                        }
                        div { class: "fee", "₹{p.fee}" }
                        span { class: "pill pill-{status_class(&p.status)}", "{status_label(&p.status)}" }
                        match p.status {
                            Status::Waiting => rsx! {
                                button { class: "btn btn-outline", onclick: move |_| set_status(p.token, Status::InRoom), "Call in" }
                                button { class: "btn btn-outline", onclick: move |_| set_status(p.token, Status::NoShow), "Skip" }
                            },
                            Status::InRoom => rsx! {
                                button { class: "btn btn-primary", onclick: move |_| set_status(p.token, Status::Done), "Mark done" }
                            },
                            _ => rsx! {},
                        }
                        button { class: "btn btn-outline more", "⋯" }
                    }
                }
            }
        }
    }
}

fn status_label(s: &Status) -> &'static str {
    match s {
        Status::Waiting => "Waiting",
        Status::InRoom => "In room",
        Status::Done => "Done",
        Status::NoShow => "No-show",
    }
}

fn status_class(s: &Status) -> &'static str {
    match s {
        Status::Waiting => "wait",
        Status::InRoom => "room",
        Status::Done => "done",
        Status::NoShow => "noshow",
    }
}

async fn tokio_sleep(secs: u64) {
    // Dioxus desktop runs on tokio.
    tokio::time::sleep(std::time::Duration::from_secs(secs)).await;
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn next_is_lowest_waiting_token() {
        assert_eq!(next_waiting(&seed()), Some(17));
    }

    #[test]
    fn no_waiting_means_none() {
        let list: Vec<Patient> = seed().into_iter().map(|mut p| { p.status = Status::Done; p }).collect();
        assert_eq!(next_waiting(&list), None);
    }
}
