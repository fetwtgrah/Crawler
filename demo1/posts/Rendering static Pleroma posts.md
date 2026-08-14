# Rendering static Pleroma posts

# 发布时间：Sat Mar 27 2021

This is post number 6 in my [100 Days To Offload](https://100daystooffload.com/) challenge.
[View all posts](../../tags/100daystooffload/) or [subscribe via RSS](../../tags/100daystooffload/index.xml).

Following on from [yesterday’s post about static tweets](../../post/render-tweets-statically), I’ve also added a shortcode for fetching posts directly from Pleroma[1](#fn:1). You can check out the code [here](https://github.com/hugomd/blog/commit/bb82a171e2fc1104726e0a25a8e5e746ee5342c2).

Unlikey for the Twitter shortcode, I don’t have to proxy requests, because the Pleroma API does not require authorisation for public posts, making the implementation much less convoluted.

Check out the example below:
> I wrote about statically rendering tweets with Hugo (the static site generator).  
>   
> The tweets on my blog no longer use Twitter's oEmbed, but are rendered in at build time. When the page loads with a tweet in it, it's all static!  
>   
> [<https://hugo.md/post/render-tweets-statically/>](https://hugo.md/post/render-tweets-statically/)  
>   
> [#100DaysToOffload](https://soykaf.org/tag/100daystooffload)  
>
> — hugo (@uoya) [March 26, 2021](https://soykaf.org/@uoya/posts/A5bLRz1f4U8hk8SPfE)

---

1. [Pleroma](https://pleroma.social) is an alternative to Mastodon, with a similar feature set, also using [ActivityPub](https://activitypub.rocks). [↩︎](#fnref:1)