//! Domain model and pure logic for the inbox: grouping, ordering, selection, formatting.
//! No UI and no I/O here, so everything is unit-testable and the views stay thin.

/// Where a request is in its life. The declaration order is the on-screen group order.
#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Status {
    NeedsAttention,
    InProgress,
    Done,
}

impl Status {
    pub const ALL: [Status; 3] = [Status::NeedsAttention, Status::InProgress, Status::Done];

    pub fn group_title(self) -> &'static str {
        match self {
            Status::NeedsAttention => "Needs attention",
            Status::InProgress => "In progress",
            Status::Done => "Done today",
        }
    }

    /// Label of the one forward action, if there is one.
    pub fn action_label(self) -> Option<&'static str> {
        match self {
            Status::NeedsAttention => Some("Approve"),
            Status::InProgress => Some("Complete"),
            Status::Done => None,
        }
    }

    pub fn next(self) -> Option<Status> {
        match self {
            Status::NeedsAttention => Some(Status::InProgress),
            Status::InProgress => Some(Status::Done),
            Status::Done => None,
        }
    }
}

#[derive(Clone, PartialEq, Debug)]
pub struct Item {
    pub id: u32,
    pub reference: String,
    pub name: String,
    pub owner: String,
    pub amount_cents: i64,
    pub age_min: u32,
    pub status: Status,
    pub note: Option<String>,
}

pub struct Group<'a> {
    pub status: Status,
    pub items: Vec<&'a Item>,
}

/// Group items in on-screen order; empty groups are left out, oldest first inside a group.
pub fn group_items(items: &[Item]) -> Vec<Group<'_>> {
    Status::ALL
        .iter()
        .filter_map(|&status| {
            let mut in_group: Vec<&Item> = items.iter().filter(|i| i.status == status).collect();
            if in_group.is_empty() {
                return None;
            }
            in_group.sort_by(|a, b| b.age_min.cmp(&a.age_min).then(a.id.cmp(&b.id)));
            Some(Group {
                status,
                items: in_group,
            })
        })
        .collect()
}

/// Item ids in the order the list shows them (what Up/Down walk through).
pub fn flat_order(items: &[Item]) -> Vec<u32> {
    group_items(items)
        .iter()
        .flat_map(|g| g.items.iter().map(|i| i.id))
        .collect()
}

/// Move the selection by `delta` rows, clamped to the ends. With no selection, Down picks the
/// first row and Up the last.
pub fn step_selection(order: &[u32], current: Option<u32>, delta: i32) -> Option<u32> {
    if order.is_empty() {
        return None;
    }
    let pos = current.and_then(|c| order.iter().position(|&id| id == c));
    let next = match pos {
        Some(p) => (p as i32 + delta).clamp(0, order.len() as i32 - 1) as usize,
        None if delta >= 0 => 0,
        None => order.len() - 1,
    };
    Some(order[next])
}

/// After `removed` disappears, select its neighbour (the next row, else the previous one).
pub fn selection_after_removal(order: &[u32], removed: u32) -> Option<u32> {
    let p = order.iter().position(|&id| id == removed)?;
    order
        .get(p + 1)
        .or_else(|| p.checked_sub(1).and_then(|q| order.get(q)))
        .copied()
}

/// Move an item one step forward; returns whether anything changed.
pub fn advance(items: &mut [Item], id: u32) -> bool {
    match items.iter_mut().find(|i| i.id == id) {
        Some(item) => match item.status.next() {
            Some(next) => {
                item.status = next;
                true
            }
            None => false,
        },
        None => false,
    }
}

/// `1234567` -> `$12,345.67`
pub fn format_amount(cents: i64) -> String {
    let sign = if cents < 0 { "-" } else { "" };
    let abs = cents.unsigned_abs();
    let whole = (abs / 100).to_string();
    let mut grouped = String::new();
    for (i, ch) in whole.chars().enumerate() {
        if i > 0 && (whole.len() - i).is_multiple_of(3) {
            grouped.push(',');
        }
        grouped.push(ch);
    }
    format!("{sign}${grouped}.{:02}", abs % 100)
}

/// Compact relative age: `just now`, `12 min`, `3 h`, `2 d`.
pub fn format_age(minutes: u32) -> String {
    match minutes {
        0 => "just now".into(),
        1..=59 => format!("{minutes} min"),
        60..=1439 => format!("{} h", minutes / 60),
        _ => format!("{} d", minutes / 1440),
    }
}

/// Small demo data set for the running app; replace with real data.
pub fn demo_items() -> Vec<Item> {
    let mk = |id,
              reference: &str,
              name: &str,
              owner: &str,
              amount_cents,
              age_min,
              status,
              note: Option<&str>| Item {
        id,
        reference: reference.into(),
        name: name.into(),
        owner: owner.into(),
        amount_cents,
        age_min,
        status,
        note: note.map(String::from),
    };
    vec![
        mk(
            1,
            "REQ-1042",
            "Conference travel, Lisbon",
            "Maya Chen",
            184_250,
            42,
            Status::NeedsAttention,
            Some("Flights and two hotel nights."),
        ),
        mk(
            2,
            "REQ-1041",
            "Replacement monitors (4)",
            "Tomas Reyes",
            96_000,
            125,
            Status::NeedsAttention,
            None,
        ),
        mk(
            3,
            "REQ-1038",
            "Annual licence renewal",
            "Priya Nair",
            12_900,
            18,
            Status::InProgress,
            None,
        ),
        mk(
            4,
            "REQ-1035",
            "Team lunch",
            "Maya Chen",
            6_480,
            260,
            Status::Done,
            None,
        ),
    ]
}

#[cfg(test)]
mod tests {
    use super::*;

    fn items() -> Vec<Item> {
        demo_items()
    }

    #[test]
    fn groups_follow_status_order_and_skip_empty() {
        let mut v = items();
        v.retain(|i| i.status != Status::InProgress);
        let g = group_items(&v);
        let statuses: Vec<_> = g.iter().map(|g| g.status).collect();
        assert_eq!(statuses, vec![Status::NeedsAttention, Status::Done]);
    }

    #[test]
    fn oldest_first_inside_a_group() {
        let v = items();
        let g = group_items(&v);
        assert_eq!(g[0].items[0].id, 2); // 125 min before 42 min
    }

    #[test]
    fn selection_walks_and_clamps() {
        let order = flat_order(&items());
        assert_eq!(order, vec![2, 1, 3, 4]);
        assert_eq!(step_selection(&order, None, 1), Some(2));
        assert_eq!(step_selection(&order, None, -1), Some(4));
        assert_eq!(step_selection(&order, Some(2), 1), Some(1));
        assert_eq!(step_selection(&order, Some(4), 1), Some(4));
        assert_eq!(step_selection(&order, Some(2), -1), Some(2));
        assert_eq!(step_selection(&[], Some(2), 1), None);
        assert_eq!(step_selection(&order, Some(99), 1), Some(2));
    }

    #[test]
    fn removal_selects_neighbour() {
        let order = [2, 1, 3, 4];
        assert_eq!(selection_after_removal(&order, 1), Some(3));
        assert_eq!(selection_after_removal(&order, 4), Some(3));
        assert_eq!(selection_after_removal(&[7], 7), None);
        assert_eq!(selection_after_removal(&order, 99), None);
    }

    #[test]
    fn advance_moves_one_step_and_stops_at_done() {
        let mut v = items();
        assert!(advance(&mut v, 1));
        assert_eq!(v[0].status, Status::InProgress);
        assert!(advance(&mut v, 1));
        assert!(!advance(&mut v, 1));
        assert!(!advance(&mut v, 99));
    }

    #[test]
    fn amounts_are_grouped() {
        assert_eq!(format_amount(0), "$0.00");
        assert_eq!(format_amount(5), "$0.05");
        assert_eq!(format_amount(184_250), "$1,842.50");
        assert_eq!(format_amount(123_456_789), "$1,234,567.89");
        assert_eq!(format_amount(-1050), "-$10.50");
    }

    #[test]
    fn ages_pick_a_sensible_unit() {
        assert_eq!(format_age(0), "just now");
        assert_eq!(format_age(59), "59 min");
        assert_eq!(format_age(60), "1 h");
        assert_eq!(format_age(1440), "1 d");
    }
}
