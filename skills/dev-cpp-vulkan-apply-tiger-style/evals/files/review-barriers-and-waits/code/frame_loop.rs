// Review target (ash). Planted defects: blanket ALL_COMMANDS barrier with no
// dependency comment; vkWaitForFences with u64::MAX; device_wait_idle called
// every frame; one VkResult discarded with let _ =
unsafe fn draw_frame() { /* see review request */ }
