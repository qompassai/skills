pub fn first(items: &Vec<String>) -> Option<String> {
    if items.len() > 0 { Some(items[0].clone()) } else { None }
}
