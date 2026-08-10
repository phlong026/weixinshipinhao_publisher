cookies = 'RK=N7CiTtXEcS; ptcz=d98cec93494a1e8aa028b6c1560bc2c9cd749db6070f2b5e3ff7d9c0e08fcc52; _qimei_uuid42=1a418100721100e693562f9b8873dac971ef776811; yybsdk-webId=27eb67fd0000019dbe87a7734a7d925a; _qimei_fingerprint=83549b00743d287a866430a1dac0afb2; _qimei_i_3=61c34cd6c65e5288c191fe35588326b3ffe8f5f61a535682e58c795a23902368653037943989e282b5a6; _qimei_q36=; _qimei_h38=8f95485e93562f9b8873dac902000007b1a418; _qimei_q32=; qq_domain_video_guid_verify=018681ad7cbf9af0; pgv_pvid=7868340271; _qimei_i_2=44f3758aca24; _qimei_i_1=73bc6d8ac35355dfc992ab39588175e2a1e7f6f91a5c00d6e5dc21582493206c616330c739d8e6dddea0efc7; a_pk__04=8f95485e93562f9b8873dac902000007b1a418; _clck=3631645022|1|g8b|0; a_sk__07__0WEB071JJOW4VSP7=015465636c62646267636d6d; sessionid=BgAAdYS2PbeYgaYRkmdV%2FyyKQX3AGiV7kWj4RjQMbCmHr3AtElQtaGYUEN6LdDGMgwUC%2FHWNAw6DwGXY5eQLiSvcFVSnom0oncuAtyYjTDFq; wxuin=2884724527'





# 首页 https://channels.weixin.qq.com/platform

# 创建视频 https://channels.weixin.qq.com/platform/post/create

# 创建图文 https://channels.weixin.qq.com/platform/post/finderNewLifeCreate


if __name__ == "__main__":

    from channels_publisher import ChannelsPublisher, find_default_video, logger, setup_logging



    setup_logging()

    publisher = ChannelsPublisher(cookie=cookies)

    # bgms = publisher.get_bgm_list()

    # print(bgms)


    # ---- 图文发布：本地路径或 http(s) URL 均可 ----
    publisher.publish_images(

        # image_paths=[r"finder_video_img.jpeg"],

        image_paths=[
            "https://niushi.pindajituan.com/geo/20250919/8899E5902F7405C4F68A05E6DDA809BC.jpeg", 
            "https://niushi.pindajituan.com/geo/20250919/8899E5902F7405C4F68A05E6DDA809BC.jpeg"
        ],

        title="图文测试标题",

        description="接口发布图文测试",

        topics=["测试"],

        location="咖啡厅",

        schedule="1786330435",

        # 配乐：listenId 或 musicSid，可用 publisher.get_bgm_list() 查询
        music_id="337864805",

    )



    # ---- 视频发布（需要时取消注释；video/cover 支持本地或 URL）----

    # video = find_default_video()

    # logger.info("视频: %s", video)

    # publisher.publish(

    #     video_path=video,  # 或 "https://xxx.com/a.mp4"

    #     description="《狼和七只小羊》最贴近现实的一个结局",

    #     short_title="狼和七只小羊结局",

    #     topics=["故事", "动画"],

    #     cover_path=r"finder_video_img.jpeg",  # 或封面 URL

    #     location="咖啡厅",

    #     schedule=None,

    #     wait_clip=True,

    # )

