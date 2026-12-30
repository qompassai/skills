export class Poller {
  private timer: ReturnType<typeof setInterval> | undefined;
  private latest: string = '';
  start(fetchText: () => Promise<string>): void {
    this.timer = setInterval(async () => {
      this.latest = await fetchText();
    }, 1000);
  }
  current(): string { return this.latest; }
}
